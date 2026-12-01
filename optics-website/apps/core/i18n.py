"""Helpers for the project's bilingual (``*_en`` / ``*_fa``) content fields.

Catalog and site-setting content is stored as paired English/Persian columns.
Every read goes through these helpers so the fallback rule is identical
everywhere:

1. the value for the requested language;
2. the value for the other language when the requested one is empty.
"""

from django.conf import settings
from django.urls import reverse
from django.utils.translation import get_language, override

PERSIAN = "fa"
ENGLISH = "en"


def current_language(request=None):
    """Return the active two-letter language code."""
    code = getattr(request, "LANGUAGE_CODE", None) or get_language() or settings.LANGUAGE_CODE
    return code.split("-")[0]


def language_codes():
    return [code for code, _name in settings.LANGUAGES]


def localized(value_en, value_fa, language_code):
    """Pick the value for ``language_code`` with a cross-language fallback."""
    if language_code == PERSIAN:
        return value_fa or value_en
    return value_en or value_fa


def localized_attr(obj, field, language_code):
    """Resolve ``obj.<field>_en`` / ``obj.<field>_fa`` for ``language_code``."""
    return localized(
        getattr(obj, f"{field}_en", "") or "",
        getattr(obj, f"{field}_fa", "") or "",
        language_code,
    )


def localized_slug(obj, language_code):
    """Persian URLs use the Persian slug when present, otherwise the English slug."""
    if language_code == PERSIAN:
        return obj.slug_fa or obj.slug_en
    return obj.slug_en


def localized_reverse(route_name, language_code, **kwargs):
    """Reverse a URL inside ``i18n_patterns`` for a specific language prefix."""
    with override(language_code):
        return reverse(route_name, kwargs=kwargs or None)
