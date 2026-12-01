from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect
from django.template.response import TemplateResponse
from django.utils.translation import get_language_from_request

from wagtail.models import Locale, Page

from apps.catalog.models import Product
from apps.core.i18n import current_language, localized_reverse

RESULTS_PER_PAGE = 10


def _page_results(search_query, language_code, request):
    pages = Page.objects.live().public().filter(depth__gt=1)
    locale = Locale.objects.filter(language_code=language_code).first()
    if locale is not None:
        pages = pages.filter(locale=locale)
    return [
        {
            "title": page.title,
            "description": page.search_description,
            "url": page.get_url(request=request),
            "kind": "page",
        }
        for page in pages.search(search_query)
        if page.get_url(request=request)
    ]


def _product_results(search_query, language_code):
    product_filter = (
        Q(name_en__icontains=search_query)
        | Q(name_fa__icontains=search_query)
        | Q(sku__icontains=search_query)
        | Q(short_description_en__icontains=search_query)
        | Q(short_description_fa__icontains=search_query)
    )
    products = (
        Product.objects.filter(
            product_filter,
            active=True,
            category__active=True,
            category__parent__active=True,
        )
        .select_related("category__parent", "primary_image")
        .order_by("sort_order", "name_en")
    )
    return [
        {
            "title": product.get_name(language_code),
            "description": product.get_short_description(language_code),
            "url": product.get_url(language_code),
            "image": product.primary_image,
            "sku": product.sku,
            "kind": "product",
        }
        for product in products
        if product.has_public_url
    ]


def search(request):
    search_query = (request.GET.get("query") or "").strip()
    language_code = current_language(request)

    results = []
    if search_query:
        # Products first: this is a catalog site and SKU matches are the most specific.
        results = _product_results(search_query, language_code) + _page_results(
            search_query, language_code, request
        )

    search_results = Paginator(results, RESULTS_PER_PAGE).get_page(request.GET.get("page"))

    return TemplateResponse(
        request,
        "search/search.html",
        {
            "search_query": search_query,
            "search_results": search_results,
            "seo_title": search_query or None,
            "robots": "noindex, follow",
        },
    )


def legacy_search_redirect(request):
    """Keep the historical un-prefixed ``/search/`` URL working.

    Search now lives inside ``i18n_patterns`` (``/en/search/``, ``/fa/search/``)
    so results, labels and product URLs always match the visitor's language.
    """
    language_code = get_language_from_request(request) or "en"
    target = localized_reverse("search", language_code)
    query_string = request.GET.urlencode()
    return redirect(f"{target}?{query_string}" if query_string else target)
