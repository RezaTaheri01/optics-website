from django.core.paginator import Paginator
from django.db.models import Q
from django.template.response import TemplateResponse
from django.urls import reverse
from django.utils.translation import get_language

from wagtail.models import Page

from apps.catalog.models import Product


def search(request):
    search_query = (request.GET.get("query") or "").strip()
    page_number = request.GET.get("page", 1)
    language_code = get_language() or "en"

    results = []
    if search_query:
        for page in Page.objects.live().public().search(search_query):
            results.append(
                {
                    "title": page.title,
                    "description": page.search_description,
                    "url": page.get_url(request=request),
                }
            )

        product_filter = (
            Q(name_en__icontains=search_query)
            | Q(name_fa__icontains=search_query)
            | Q(sku__icontains=search_query)
            | Q(short_description_en__icontains=search_query)
            | Q(short_description_fa__icontains=search_query)
        )
        for product in (
            Product.objects.filter(product_filter, active=True)
            .select_related("category__parent")
            .order_by("sort_order", "name_en")
        ):
            category = product.category
            if not category.parent_id:
                continue
            parent = category.parent
            if language_code == "fa":
                main_slug = parent.slug_fa or parent.slug_en
                sub_slug = category.slug_fa or category.slug_en
                product_slug = product.slug_fa or product.slug_en
                title = product.name_fa or product.name_en
                description = product.short_description_fa or product.short_description_en
            else:
                main_slug = parent.slug_en
                sub_slug = category.slug_en
                product_slug = product.slug_en
                title = product.name_en
                description = product.short_description_en or product.short_description_fa

            with_url = reverse(
                "catalog:product_detail",
                kwargs={
                    "main_slug": main_slug,
                    "sub_slug": sub_slug,
                    "product_slug": product_slug,
                },
            )
            results.append(
                {
                    "title": title,
                    "description": description,
                    "url": with_url,
                }
            )

    paginator = Paginator(results, 10)
    search_results = paginator.get_page(page_number)

    return TemplateResponse(
        request,
        "search/search.html",
        {
            "search_query": search_query,
            "search_results": search_results,
        },
    )
