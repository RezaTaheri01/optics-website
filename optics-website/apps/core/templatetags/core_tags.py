"""Shared template tags.

{% language_links as links %}      language switcher + hreflang data
{% localized obj "name" %}           bilingual field with fallback
{% url_with_page page_number %}      current query string with ``page`` replaced
"""

from django import template
from django.urls import translate_url
from django.utils.translation import override

from apps.core.i18n import current_language, language_codes, localized_attr

register = template.Library()

NATIVE_NAMES = {"en": "English", "fa": "فارسی"}
SHORT_NAMES = {"en": "EN", "fa": "FA"}


def _wagtail_page_urls(page, request):
    """Live translations of a Wagtail page, keyed by language code."""
    urls = {}
    try:
        translations = page.get_translations(inclusive=True).live().select_related("locale")
    except Exception:
        return urls
    for translation in translations:
        code = translation.locale.language_code
        url = translation.get_url(request=request)
        if url and code not in urls:
            urls[code] = url
    return urls


def _path_urls(request):
    """Translate the current i18n-prefixed path (preserving the query string)."""
    urls = {}
    query = request.GET.urlencode()
    for code in language_codes():
        with override(code):
            url = translate_url(request.path, code)
        if url == request.path and not request.path.startswith(f"/{code}/"):
            continue  # Could not be translated (e.g. a 404 page).
        urls[code] = f"{url}?{query}" if query else url
    return urls


@register.simple_tag(takes_context=True)
def language_links(context):
    """Return ``[{code, name, short_name, url, absolute_url, is_current, exists}]`` for every language.

    Priority: explicit ``language_switch_urls`` (catalog views) → Wagtail page
    translations → translated request path → language home page.  Languages
    without an equivalent page link to that language's home page and are
    flagged ``exists=False`` so they are excluded from hreflang alternates.
    """
    request = context.get("request")
    current = current_language(request)
    explicit = context.get("language_switch_urls") or {}
    page = context.get("page")

    if explicit:
        urls = {code: url for code, url in explicit.items() if url}
    elif page is not None and hasattr(page, "get_translations"):
        urls = _wagtail_page_urls(page, request)
    elif request is not None:
        urls = _path_urls(request)
    else:
        urls = {}

    def absolute(url):
        return request.build_absolute_uri(url) if request is not None else url

    return [
        {
            "code": code,
            "absolute_url": absolute(urls.get(code) or f"/{code}/"),
            "name": NATIVE_NAMES.get(code, code),
            "short_name": SHORT_NAMES.get(code, code.upper()),
            "url": urls.get(code) or f"/{code}/",
            "exists": code in urls,
            "is_current": code == current,
        }
        for code in language_codes()
    ]


@register.simple_tag(takes_context=True)
def localized(context, obj, field):
    """``{% localized category "name" %}`` → ``name_fa``/``name_en`` with fallback."""
    if obj is None:
        return ""
    return localized_attr(obj, field, current_language(context.get("request")))


@register.simple_tag(takes_context=True)
def url_with_page(context, page_number):
    """Current URL query string with ``page`` set (keeps filters and search terms)."""
    request = context["request"]
    params = request.GET.copy()
    params["page"] = page_number
    return f"?{params.urlencode()}"
