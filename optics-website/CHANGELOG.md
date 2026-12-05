# Changelog

## 2026-12 — Security and release hygiene follow-up

* Replaced `eval()` in the PO parser with `ast.literal_eval()` so translation
  catalogs are parsed as data rather than executable Python.
* Made `X-Forwarded-Proto` trust opt-in for deployments behind a trusted proxy.
* Made HSTS subdomain coverage configurable and disabled it by default.
* Added `RUN_MIGRATIONS` and `RUN_COLLECTSTATIC` entrypoint switches while
  preserving the existing enabled-by-default behavior.
* Added logging to previously silent navigation, site-settings, and image URL
  fallback paths.
* Rewrote the root README as a concise GitHub landing page with setup, tests,
  deployment, project status, and security guidance.
* Excluded local environment secrets and generated Python cache files from
  the cleaned source archive. Any credentials previously shared still need
  to be rotated outside this repository.

## 2026-12 — Audit, redesign and cleanup pass

Scope: full redesign of the public site (home, catalog index, main category,
subcategory listing, product detail, search, content pages, error pages),
site-wide dark mode, an i18n consistency audit, architecture cleanup and bug
fixes. **No URL was removed, no data migration was required, and no existing
field was changed.** The only schema change is additive (an optional `body`
StreamField on About/Contact/Services pages).

Verification at hand-off:

| Check | Result |
| --- | --- |
| `manage.py check` | no issues |
| `manage.py makemigrations --check` | no changes |
| `manage.py test` (SQLite, `config.settings.test`) | **48 tests OK** (31 original + 17 new) |
| `python scripts/i18n_audit.py .` | **0 issues** (was 13) |
| Crawl of ~40 URLs in en + fa with seeded demo data | 200 / expected 302 / 404, no raw template output |
| Headless Chromium (light, dark, desktop, 390px mobile, RTL) | no JS errors, no horizontal overflow |
| WCAG contrast of theme tokens | all text pairs ≥ 4.5:1 in both themes |

---

### 1. Structural changes (before → after)

| Area | Before | After | Why |
| --- | --- | --- | --- |
| Shared helpers | Language fallback, localized URL/slug lookup and SEO helpers duplicated across `catalog/views.py`, `config/seo.py`, context processors and templates | New app **`apps/core`** (`i18n.py`, `seo.py`, `templatetags/core_tags.py`) used everywhere | One implementation of "requested language → fallback language"; removes duplicate logic |
| Catalog models | Views/templates picked `name_en`/`name_fa` etc. by hand | Method-only helpers on `Category`, `Product`, `ProductImage`, `SpecificationDefinition` (`get_name`, `get_description`, `get_url(lang)`, `get_language_urls`, `get_seo_*`, …). **No schema change** | Keeps presentation logic out of templates |
| Template inheritance | `base.html` had no `title`/`robots` blocks; head meta, header, footer inline; catalog partials in `templates/includes/catalog/`; ad-hoc `_*_item.html` partials | `base.html` blocks: `title`, `title_suffix`, `robots`, `structured_data`, `extra_css`, `body_class`, `content`, `extra_js`. Partials in `templates/includes/` (`seo_meta`, `header`, `mega_menu`, `footer`, `icon`, `breadcrumbs`, `pagination`, `page_hero`, `section_header`, `block_styles`, `block_scripts`, `streamfield`). Catalog partials moved to the owning app: `apps/catalog/templates/catalog/includes/` | Standard Django layout: app templates live with their app |
| StreamField block templates | Each block shipped its own CSS file, item partials duplicated markup | Blocks receive pre-resolved `items` from `get_context()`; shared cards (`catalog/includes/product_card.html`, `category_card.html`); logo marquee partial `pages/blocks/includes/logo_marquee.html` | Removes duplicated markup, filters inactive data in one place |
| CSS | 20 per-block files, hard-coded colours, physical (`left/right`) properties | Token-driven set: `base/{variables,reset,typography,global,rtl}`, `layout/{container,header,navigation,footer}`, `components/components`, `blocks/{hero,content,showcase,logos,call-to-action}`, `pages/{catalog,product-detail,search}`. Logical properties throughout | Centralized theme, easy dark mode, RTL by default |
| JavaScript | `config.js` (empty) loaded on every page, `products-menu.js` | `theme.js`, `navigation.js` (header, mega menu, drawer, search panel, language menu), `hero-carousel.js`, `showcase.js`, `product-gallery.js`; block scripts loaded only when blocks exist | Dead file removed, one responsibility per file |
| Search URL | `/search/` outside `i18n_patterns` | `/<lang>/search/` (name `search`); legacy `/search/` kept as a redirect (name `search_legacy`) that preserves the query string | Results/labels/product URLs always match the language; old links still work |
| Content pages | About/Contact/Services had no editable body | Optional `body = StreamField(PageContentBlock, blank=True)` (migration `pages/0005`) | Editors can add content; empty body renders as before |
| Settings | `LANGUAGES` names untranslated, no SQLite test settings | `gettext_lazy` names, `WAGTAIL_SITE_NAME` from env, `config/settings/test.py` (SQLite) | Admin language names translate; tests run without PostgreSQL |
| Dead code | `pages/views.py`, `pages/admin.py`, `pages/tests.py` (empty `startapp` stubs with unused imports), `static/js/config.js`, `products-menu.js`, `home.css`, old block CSS, unused import in `home/models.py` | Removed | Cleanup (no behaviour change) |

Placeholder apps `apps/quotes`, `apps/partnerships`, `apps/news`,
`apps/newsletter` were kept untouched (see follow-ups).

### 2. Design system & redesign

* Visual language adapted from the phy-labs.com/en reference (sticky header that
  overlays a full-bleed dark hero, products mega-menu with image previews,
  globe language menu, product showcase with picker tiles, logo strip, generous
  spacing and a strict type hierarchy) but restyled as a distinct
  "spectral precision" identity: ink-navy surfaces, cobalt primary (`#1d4ed8`
  / dark `#7ea6ff`), cyan accent and a thin spectrum-gradient hairline.
* Pages redesigned: home (all StreamField blocks), catalog index, main
  category, subcategory listing (with pagination and sticky sidebar of sibling
  subcategories), product detail (gallery with thumbnails, key facts, specs
  table, related products, quotation CTA), search, About / Services / Contact,
  404 and 500.
* Font stacks: Inter (Latin) and Vazirmatn (Persian) when installed, otherwise
  system fonts. No web fonts are downloaded (see follow-ups).

### 3. Dark mode

* All colours are CSS custom properties in `static/css/base/variables.css`;
  `[data-theme="dark"]` overrides the same tokens. Components never hard-code
  colours.
* Inline bootstrap in `<head>` (base.html and 500.html) sets `data-theme`
  before first paint: saved `localStorage.theme` → otherwise
  `prefers-color-scheme`. Storage access is wrapped in `try/catch` so blocked
  storage (privacy mode) still gets a theme.
* Header toggle button (`data-theme-toggle`, `aria-pressed`, translated label)
  persists the choice; `theme.js` also follows OS changes until the user picks
  a theme. Each theme sets CSS `color-scheme`, and `theme.js` updates
  `meta[name=theme-color]`, so native form controls and browser chrome match.
* Measured contrast (WCAG 2.x): light — body 11.7, muted 5.5, primary on surface
  6.7, button text 6.7; dark — body 13.1, muted 7.7, primary 7.6–8.2, button
  text 8.0; inverse/hero muted 7.8.

### 4. Bugs found and fixed

| # | Bug | Root cause | Fix |
| --- | --- | --- | --- |
| 1 | Product description HTML shown as escaped text | RichText field rendered without `|richtext` | Render with `{{ description|richtext }}` |
| 2 | Home showcase crashed (`NoReverseMatch`) or linked to 404 when a selected category/product was deleted or made inactive; tab/panel counts diverged and broke the showcase JS | Template reversed URLs for every chooser value without checking state | `CategoryShowcaseBlock`/`ProductShowcaseBlock.get_context()` build `items` from active objects only; triggers and panels come from the same list |
| 3 | SEO image fallback produced empty `og:image` | Used non-existent `image.url` on a Wagtail image | `apps/core/seo.image_url()` uses a rendition |
| 4 | `og:image` broken with absolute storage URLs (S3/CDN) | Always prefixed with the request host | Prefix only relative URLs |
| 5 | Persian pages used the English meta description | Fallback chain ignored `seo_description_fa` | `get_seo_description(lang)` |
| 6 | `{% block title %}` in 404 and search had no effect | `base.html` had no `title` block | Title/robots blocks added to base |
| 7 | 500 page always `lang="en" dir="ltr"` | Hard-coded attributes | Uses `get_current_language(_bidi)`, self-contained (no context processors) |
| 8 | Search mixed languages, returned pages from every locale and products from inactive categories | View outside `i18n_patterns`; no locale/active filtering | Moved under `i18n_patterns`, filters by locale and active category chain; legacy redirect kept |
| 9 | Persian search counts/pagination shown in English | `blocktrans` without `trimmed` → msgid with whitespace never matched `.po` | `blocktrans trimmed` with `count` plural |
| 10 | Sitemap listed subcategories/products under inactive parents | Only the object's own `active` flag checked | Filter on the full parent chain |
| 11 | Templates lost `html_dir`/`home_url` when SiteSettings missing | Context processor returned early with `{}` | Always returns defaults |
| 12 | Subcategory listing had no pagination | Unbounded queryset | 12 per page, `page_obj`, page > 1 is `noindex`, invalid pages fall back |
| 13 | About/Contact/Services pages had no editable content | No body field | Optional StreamField + migration `pages/0005` |
| 14 | `makemigrations --check` failed on a fresh checkout | Model drift in `home` | Migration `home/0004_alter_homepage_body` |
| 15 | Empty `config.js` requested on every page | Leftover file | Removed |
| 16 | Screen readers read duplicated marquee logos; gaps appeared with few logos | First clone pass not `aria-hidden`; fixed-count cloning | Clones `aria-hidden` + `tabindex=-1`; repeat until each half ≥ viewport; needs ≥ 4 logos, otherwise static centred row |
| 17 | Skip link reached after the whole header | Placed after `<header>` | First focusable element in `<body>` |
| 18 | Gallery "image n of m" off by one | `forloop.counter0` used for a human label | `forloop.counter` |
| 19 | Language switcher inconsistent; hid languages without a translated slug | Two implementations; filtered out missing translations | Single `language_links` tag: always lists every language, falls back to the language home |
| 20 | Navigation queries ran on every Wagtail admin request | Eager context processor | Lazy (`SimpleLazyObject`) |
| 21 | Hero carousel rendered one `<h1>` per slide | Every slide used the same template | `hero-carousel.js` turns the heading of every non-first slide into an `<h2>`; inactive slides are `inert` |
| 22 | Theme bootstrap threw when storage was blocked (no theme applied) | `localStorage` access not guarded | `try/catch` around storage only |
| 23 | Mobile drawer sized to the header instead of the viewport | `backdrop-filter` on the header creates a containing block for `position: fixed` | Disabled below 1024px |
| 24 | Hard-coded strings / aria-labels (see i18n report) | Missing `{% trans %}` | Wrapped and translated |

### 5. i18n report

Audit tool: `python3 scripts/i18n_audit.py .` (static scan of every template
for text nodes and `alt`/`title`/`placeholder`/`aria-label` attributes outside
`{% trans %}`, plus msgid coverage of every `.po` file).

**Before (13 issues)**

```
apps/catalog/templates/catalog/product_detail.html:31             text "SKU:"
pages/templates/pages/blocks/_category_showcase_item.html:12       text "Explore category"
pages/templates/pages/blocks/_category_showcase_item.html:14       text "Explore category"
pages/templates/pages/blocks/_product_showcase_item.html:12        text "View product"
pages/templates/pages/blocks/_product_showcase_item.html:14        text "View category"
pages/templates/pages/blocks/category_showcase_block.html:26       aria-label "Choose a category"
pages/templates/pages/blocks/logo_grid_block.html:12               aria-label "Organization logos"
pages/templates/pages/blocks/partnership_block.html:10             aria-label "Partner logos"
pages/templates/pages/blocks/product_showcase_block.html:26        aria-label "Choose a product"
search/templates/search/search.html:28   [en, fa] msgid missing ("%(counter)s result", untrimmed blocktrans)
search/templates/search/search.html:54   [en, fa] msgid missing ("Page %(current)s of %(total)s", untrimmed)
```

**After: 0 issues.** 92 msgids, present in both `en` and `fa` catalogs (en uses
msgid fallback, fa fully translated, plural forms set). Obsolete entries were
removed and `.mo` files recompiled.

Persian corrections made: `SKU` → `کد محصول (SKU)`, `Contact` → `تماس با ما`,
`Subcategories` → `زیردسته‌ها`; admin language names `English` → `انگلیسی`,
`Persian` → `فارسی`. The language switcher shows native names (English / فارسی).

### 6. Files touched

* **Added:** `apps/core/*` (incl. `tests.py`), `config/settings/test.py`,
  `home/migrations/0004_alter_homepage_body.py`,
  `pages/migrations/0005_aboutpage_body_contactpage_body_servicespage_body.py`,
  `apps/catalog/templates/catalog/includes/{product_card,category_card,product_gallery,product_specifications}.html`,
  `pages/templates/pages/blocks/includes/logo_marquee.html`,
  `templates/includes/{seo_meta,mega_menu,icon,breadcrumbs,pagination,page_hero,section_header,block_styles,block_scripts}.html`,
  `static/css/{components/components,blocks/content,blocks/logos,blocks/showcase}.css`,
  `static/js/{theme,navigation}.js`, `scripts/i18n_audit.py`, `CHANGELOG.md`.
* **Modified:** `apps/catalog/{models,views,context_processors}.py` and all
  catalog templates; `apps/site_settings/context_processors.py`;
  `config/{urls,seo}.py`, `config/settings/base.py`; `home/models.py`,
  `home/templates/home/home_page.html`; `pages/{models,blocks}.py` and all page
  and block templates; `search/views.py`, `search/templates/search/search.html`;
  `templates/{base,404,500}.html`, `templates/includes/{header,footer,streamfield}.html`;
  all remaining CSS files; `static/js/{hero-carousel,showcase,product-gallery}.js`;
  `locale/{en,fa}/LC_MESSAGES/django.{po,mo}`; `README.md`.
* **Removed:** `pages/{views,admin,tests}.py` (empty stubs),
  `pages/templates/pages/blocks/_{category,product}_showcase_item.html`,
  `templates/includes/catalog/*` (moved to the catalog app),
  `static/js/{config,products-menu}.js`, `static/css/pages/home.css`,
  `static/css/blocks/{applications,category-showcase,image-text,logo-grid,partnership,product-showcase,quote-request-cta,rich-text,statistics}.css`.
* Line endings normalized from CRLF to LF. `media/` is byte-identical.
* Not shipped: `.env` (contained real secrets — **rotate them**; use
  `.env.example`), databases, `__pycache__`, `staticfiles/`.

### 7. Deploy

```bash
pip install -r requirements.txt
python manage.py migrate            # applies home/0004 and pages/0005 (additive)
python manage.py compilemessages    # .mo files are included, but recompile after edits
python manage.py collectstatic --noinput
```

Old static paths (`js/config.js`, `css/pages/home.css`, per-block CSS) are no
longer referenced; clear CDN caches if they were cached aggressively.

### 8. Follow-ups (need a decision or human review)

1. **Human review of the Persian copy** — all new UI strings were translated
   by the developer; a native copy-editor should review `locale/fa/LC_MESSAGES/django.po`.
2. **Admin-only strings** — model `verbose_name`, `help_text` and validation
   messages in `apps/catalog`, `pages` and `apps/site_settings` are still plain
   strings (not shown on the public site). Wrap them in `gettext_lazy` if the
   Wagtail admin should be fully Persian; that produces no-op migrations.
3. **Placeholder apps** (`quotes`, `partnerships`, `news`, `newsletter`) are
   empty; keep or remove from `INSTALLED_APPS` once the roadmap is decided.
4. **CTA links** use `URLBlock`, which rejects relative URLs such as
   `/en/contact/`; consider a `PageChooserBlock` + external URL pair.
5. **Fonts** — Inter/Vazirmatn are only used when installed on the visitor's
   device. Self-host the WOFF2 files under `static/fonts/` (with `@font-face`)
   for consistent typography, especially for Persian.
6. **Browser support** — the design uses `color-mix()` and `:has()`
   (all evergreen browsers since 2023); older browsers fall back to solid
   tokens with minor visual differences.
7. **Multiple hero blocks** on one page still each emit an `<h1>` server-side
   (the carousel fixes it client-side); editors should use one hero per page.
8. **Quotation flow** is a `mailto:` link (falls back from `quotation_email` to
   `email`); a real quote form belongs in `apps/quotes`.
