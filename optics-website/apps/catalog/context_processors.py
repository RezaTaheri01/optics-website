from django.db.models import Prefetch
from django.urls import reverse

from .models import Category


def product_navigation(request):
    """Expose the active catalog hierarchy using language-neutral presentation data."""
    language_code = getattr(request, "LANGUAGE_CODE", "en")
    is_persian = language_code == "fa"

    main_categories = (
        Category.objects.filter(active=True, parent__isnull=True)
        .order_by("sort_order", "name_en")
        .prefetch_related(
            Prefetch(
                "children",
                queryset=Category.objects.filter(active=True).order_by(
                    "sort_order", "name_en"
                ),
            )
        )
    )

    navigation_categories = []
    for category in main_categories:
        main_slug = (category.slug_fa or category.slug_en) if is_persian else category.slug_en
        main_name = (category.name_fa or category.name_en) if is_persian else category.name_en

        subcategories = []
        for child in category.children.all():
            sub_slug = (child.slug_fa or child.slug_en) if is_persian else child.slug_en
            sub_name = (child.name_fa or child.name_en) if is_persian else child.name_en
            subcategories.append(
                {
                    "name": sub_name,
                    "url": reverse(
                        "catalog:subcategory_detail",
                        kwargs={"main_slug": main_slug, "sub_slug": sub_slug},
                    ),
                }
            )

        navigation_categories.append(
            {
                "name": main_name,
                "url": reverse(
                    "catalog:main_category_detail",
                    kwargs={"main_slug": main_slug},
                ),
                "subcategories": subcategories,
            }
        )

    return {
        "header_categories": navigation_categories,
        "catalog_url": reverse("catalog:index"),
    }
