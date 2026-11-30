
from django.db.models import Prefetch
from django.http import Http404
from django.shortcuts import render

from .models import Category


def get_language_switch_urls(en_url, fa_url):
    return {
        "en": en_url,
        "fa": fa_url,
    }


def get_category_by_slug(slug, language_code, **filters):
    slug_field = "slug_fa" if language_code == "fa" else "slug_en"

    category = Category.objects.filter(
        **filters,
        **{slug_field: slug},
    ).first()

    # Persian slug fallback to English slug.
    if category is None and language_code == "fa":
        category = Category.objects.filter(
            **filters,
            slug_en=slug,
        ).first()

    if category is None:
        raise Http404("Category not found.")

    return category


def catalog_index(request):
    main_categories = (
        Category.objects
        .filter(active=True, parent__isnull=True)
        .prefetch_related(
            Prefetch(
                "children",
                queryset=Category.objects.filter(active=True),
            )
        )
    )

    context = {
        "main_categories": main_categories,
        "language_switch_urls": get_language_switch_urls(
            "/en/catalog/",
            "/fa/catalog/",
        ),
    }

    return render(
        request,
        "catalog/catalog_index.html",
        context,
    )


def main_category_detail(request, main_slug):
    main_category = get_category_by_slug(
        main_slug,
        request.LANGUAGE_CODE,
        parent__isnull=True,
        active=True,
    )

    subcategories = Category.objects.filter(
        parent=main_category,
        active=True,
    )

    context = {
        "main_category": main_category,
        "subcategories": subcategories,
        "breadcrumbs": [main_category],
        "language_switch_urls": get_language_switch_urls(
            f"/en/catalog/{main_category.slug_en}/",
            f"/fa/catalog/{main_category.slug_fa or main_category.slug_en}/",
        ),
    }

    return render(
        request,
        "catalog/main_category_detail.html",
        context,
    )


def subcategory_detail(request, main_slug, sub_slug):
    main_category = get_category_by_slug(
        main_slug,
        request.LANGUAGE_CODE,
        parent__isnull=True,
        active=True,
    )

    subcategory = get_category_by_slug(
        sub_slug,
        request.LANGUAGE_CODE,
        parent=main_category,
        active=True,
    )

    context = {
        "main_category": main_category,
        "subcategory": subcategory,
        "breadcrumbs": [main_category, subcategory],
        "language_switch_urls": get_language_switch_urls(
            f"/en/catalog/{main_category.slug_en}/{subcategory.slug_en}/",
            (
                f"/fa/catalog/"
                f"{main_category.slug_fa or main_category.slug_en}/"
                f"{subcategory.slug_fa or subcategory.slug_en}/"
            ),
        ),
    }

    return render(
        request,
        "catalog/subcategory_detail.html",
        context,
    )
