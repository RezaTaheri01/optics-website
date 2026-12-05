#!/usr/bin/env python3
"""Static i18n audit for Django/Wagtail templates.

Reports:
  * hard-coded user-facing text nodes in templates,
  * hard-coded alt/title/placeholder/aria-label/data-*-label attribute values,
  * translatable msgids used in templates/Python that are missing or empty in .po files,
  * obsolete .po entries no longer used by the code.

Usage: python scripts/i18n_audit.py [project_root]
"""
import ast
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
SKIP_DIRS = {"venv", ".venv", "node_modules", "staticfiles", "media", "__pycache__", "migrations"}
ATTRS = {"alt", "title", "placeholder", "aria-label", "aria-description", "aria-roledescription"}
LETTER = re.compile(r"[A-Za-z\u0600-\u06FF]{2,}")
# Strings that are intentionally not translated (brand marks, native language names, units).
ALLOW = {"EN", "FA", "فارسی", "English", "PO"}

def blank(match):
    return re.sub(r"[^\n]", " ", match.group(0))

def strip_template(src):
    src = re.sub(r"\{#.*?#\}", blank, src, flags=re.S)
    src = re.sub(r"\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}", blank, src, flags=re.S)
    src = re.sub(r"\{%\s*(blocktrans|blocktranslate)\b.*?\{%\s*end\1\s*%\}", blank, src, flags=re.S)
    src = re.sub(r"\{%\s*block\s+(body_class|robots|og_type|title_suffix|title|html_class)\s*%\}.*?\{%\s*endblock[^%]*%\}", blank, src, flags=re.S)
    src = re.sub(r"\{%.*?%\}", blank, src, flags=re.S)
    src = re.sub(r"\{\{.*?\}\}", blank, src, flags=re.S)
    return src

class Finder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues = []
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        line = self.getpos()[0]
        for name, value in attrs:
            if not value:
                continue
            if name in ATTRS or (name.startswith("data-") and name.endswith("-label")):
                text = value.strip()
                if LETTER.search(text) and text not in ALLOW:
                    self.issues.append((line, f'attribute {name}="{text}"'))
    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1
    def handle_data(self, data):
        if self.skip:
            return
        text = " ".join(data.split())
        if LETTER.search(text) and text not in ALLOW:
            line = self.getpos()[0] + data[: len(data) - len(data.lstrip())].count("\n")
            self.issues.append((line, f'text "{text}"'))

TRANS_RE = re.compile(r"\{%\s*(?:trans|translate)\s+(\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*')")
BLOCK_RE = re.compile(r"\{%\s*(blocktrans|blocktranslate)\b([^%]*)%\}(.*?)\{%\s*end\1\s*%\}", re.S)
PY_RE = re.compile(r"\b(?:gettext|gettext_lazy|_|pgettext|ngettext)\(\s*(\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*')")

def norm_block(body, trimmed):
    body = re.sub(r"\{\{\s*(\w+)\s*\}\}", r"%(\1)s", body)
    if trimmed:
        body = " ".join(line.strip() for line in body.strip().splitlines())
    return body

def iter_files(suffixes):
    for path in ROOT.rglob("*"):
        if path.suffix in suffixes and not (set(path.relative_to(ROOT).parts) & SKIP_DIRS):
            yield path

def used_msgids():
    ids = {}
    for path in iter_files({".html", ".txt"}):
        src = path.read_text(encoding="utf-8")
        for m in TRANS_RE.finditer(src):
            ids.setdefault(m.group(1)[1:-1], f"{path.relative_to(ROOT)}:{src[:m.start()].count(chr(10)) + 1}")
        for m in BLOCK_RE.finditer(src):
            singular = m.group(3).split("{% plural %}")[0]
            ids.setdefault(norm_block(singular, "trimmed" in m.group(2)), f"{path.relative_to(ROOT)}:{src[:m.start()].count(chr(10)) + 1}")
    for path in iter_files({".py"}):
        if path.name == "i18n_audit.py":
            continue
        src = path.read_text(encoding="utf-8")
        for m in PY_RE.finditer(src):
            ids.setdefault(m.group(1)[1:-1], f"{path.relative_to(ROOT)}:{src[:m.start()].count(chr(10)) + 1}")
    return ids

def parse_po(path):
    entries, msgid, msgstr, fuzzy, state = {}, None, None, False, None
    def flush():
        if msgid is not None and msgid != "":
            entries[msgid] = (msgstr, fuzzy)
    for raw in path.read_text(encoding="utf-8").splitlines() + [""]:
        line = raw.strip()
        if line.startswith("#,") and "fuzzy" in line:
            fuzzy = True
        elif line.startswith("msgid "):
            flush(); msgid, msgstr, state = ast.literal_eval(line[6:]), "", "id"
        elif line.startswith("msgid_plural"):
            state = "plural"
        elif line.startswith("msgstr"):
            state = "str"; msgstr += ast.literal_eval(line.split(" ", 1)[1])
        elif line.startswith('"'):
            if state == "id": msgid += ast.literal_eval(line)
            elif state == "str": msgstr += ast.literal_eval(line)
        elif not line:
            flush(); msgid, msgstr, fuzzy, state = None, None, False, None
    return entries

def main():
    total = 0
    print("# Hard-coded strings in templates\n")
    for path in sorted(iter_files({".html"})):
        finder = Finder()
        finder.feed(strip_template(path.read_text(encoding="utf-8")))
        for line, issue in finder.issues:
            total += 1
            print(f"{path.relative_to(ROOT)}:{line}: {issue}")
    ids = used_msgids()
    print(f"\n# Catalog coverage ({len(ids)} msgids used)\n")
    for po in sorted(ROOT.glob("locale/*/LC_MESSAGES/django.po")):
        lang = po.parts[-3]
        entries = parse_po(po)
        for msgid, where in sorted(ids.items()):
            if msgid not in entries:
                total += 1; print(f"[{lang}] MISSING  {where}: {msgid!r}")
            elif lang != "en" and (not entries[msgid][0] or entries[msgid][1]):
                total += 1; print(f"[{lang}] UNTRANSLATED/FUZZY {where}: {msgid!r}")
        for msgid in sorted(set(entries) - set(ids)):
            print(f"[{lang}] obsolete (unused) entry: {msgid!r}")
    print(f"\nTotal issues: {total}")
    return 1 if total else 0

if __name__ == "__main__":
    sys.exit(main())
