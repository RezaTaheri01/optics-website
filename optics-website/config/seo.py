from html import escape

from django.http import HttpResponse
from django.urls import reverse
from django.utils.translation import override
from wagtail.models import Page

from apps.catalog.models import Category, Product


def _absolute(request, path):
    return request.build_absolute_uri(path)


def _language_url(route_name, language_code, **kwargs):
    with override(language_code):
        return reverse(route_name, kwargs=kwargs)


def _catalog_urls(request):
    for category in Category.objects.filter(active=True).select_related("parent"):
        if category.parent_id is None:
            yield {
                "en": _language_url(
                    "catalog:main_category_detail",
                    "en",
                    main_slug=category.slug_en,
                ),
                "fa": _language_url(
                    "catalog:main_category_detail",
                    "fa",
                    main_slug=category.slug_fa or category.slug_en,
                ),
            }
        else:
            yield {
                "en": _language_url(
                    "catalog:subcategory_detail",
                    "en",
                    main_slug=category.parent.slug_en,
                    sub_slug=category.slug_en,
                ),
                "fa": _language_url(
                    "catalog:subcategory_detail",
                    "fa",
                    main_slug=category.parent.slug_fa or category.parent.slug_en,
                    sub_slug=category.slug_fa or category.slug_en,
                ),
            }

    for product in (
        Product.objects.filter(active=True)
        .select_related("category__parent")
        .order_by("pk")
    ):
        category = product.category
        if not category.parent_id:
            continue
        parent = category.parent
        yield {
            "en": _language_url(
                "catalog:product_detail",
                "en",
                main_slug=parent.slug_en,
                sub_slug=category.slug_en,
                product_slug=product.slug_en,
            ),
            "fa": _language_url(
                "catalog:product_detail",
                "fa",
                main_slug=parent.slug_fa or parent.slug_en,
                sub_slug=category.slug_fa or category.slug_en,
                product_slug=product.slug_fa or product.slug_en,
            ),
        }


def sitemap(request):
    """Small, explicit XML sitemap for Wagtail and catalog URLs."""
    entries = [
        {
            "en": _language_url("catalog:index", "en"),
            "fa": _language_url("catalog:index", "fa"),
        }
    ]

    for page in Page.objects.live().public():
        try:
            en = page.get_translations(inclusive=True).filter(locale__language_code="en", live=True).first()
            fa = page.get_translations(inclusive=True).filter(locale__language_code="fa", live=True).first()
            current = page
            if en or fa:
                entries.append(
                    {
                        "en": en.get_url(request=request) if en else None,
                        "fa": fa.get_url(request=request) if fa else None,
                    }
                )
            elif current.get_url(request=request):
                entries.append({"en": current.get_url(request=request), "fa": None})
        except Exception:
            continue

    entries.extend(_catalog_urls(request))

    seen = set()
    urls = []
    for entry in entries:
        for language_code in ("en", "fa"):
            path = entry.get(language_code)
            if not path:
                continue
            absolute = path if path.startswith("http") else _absolute(request, path)
            if absolute in seen:
                continue
            seen.add(absolute)
            urls.append(
                f"""<url><loc>{escape(absolute)}</loc></url>"""
            )

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(urls)
        + "</urlset>"
    )
    return HttpResponse(xml, content_type="application/xml")


def robots(request):
    sitemap_url = _absolute(request, reverse("sitemap"))
    body = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin/\n"
        "Disallow: /django-admin/\n"
        "Disallow: /search/\n"
        f"Sitemap: {sitemap_url}\n"
    )
    return HttpResponse(body, content_type="text/plain")
