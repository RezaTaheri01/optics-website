"""sitemap.xml and robots.txt."""

from html import escape

from django.http import HttpResponse
from django.urls import reverse
from wagtail.models import Page

from apps.catalog.models import Category, Product
from apps.core.i18n import language_codes, localized_reverse


def _catalog_paths():
    for code in language_codes():
        yield localized_reverse("catalog:index", code)

    for category in Category.objects.filter(active=True).select_related("parent"):
        if category.parent_id and not category.parent.active:
            continue
        for code in language_codes():
            yield category.get_url(code)

    products = (
        Product.objects.filter(active=True, category__active=True)
        .select_related("category__parent")
        .order_by("pk")
    )
    for product in products:
        if not product.has_public_url or not product.category.parent.active:
            continue
        for code in language_codes():
            yield product.get_url(code)


def _page_urls(request):
    for page in Page.objects.live().public().filter(depth__gt=1):
        try:
            url = page.get_url(request=request)
        except Exception:
            continue
        if url:
            yield url


def sitemap(request):
    """Explicit XML sitemap covering Wagtail pages (all locales) and the catalog."""
    seen = set()
    entries = []
    for path in [*_page_urls(request), *_catalog_paths()]:
        absolute = path if path.startswith("http") else request.build_absolute_uri(path)
        if absolute in seen:
            continue
        seen.add(absolute)
        entries.append(f"<url><loc>{escape(absolute)}</loc></url>")

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(entries)
        + "</urlset>"
    )
    return HttpResponse(xml, content_type="application/xml")


def robots(request):
    sitemap_url = request.build_absolute_uri(reverse("sitemap"))
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /django-admin/",
        "Disallow: /search/",
        *[f"Disallow: /{code}/search/" for code in language_codes()],
        f"Sitemap: {sitemap_url}",
    ]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain")
