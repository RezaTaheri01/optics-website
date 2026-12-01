from django.urls import reverse
from django.db.models import Prefetch

from .models import Category


def product_navigation(request):
    """Expose active category hierarchy to the global Products navigation."""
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
        if is_persian:
            main_slug = category.slug_fa or category.slug_en
            main_name = category.name_fa or category.name_en
        else:
            main_slug = category.slug_en
            main_name = category.name_en

        main_url = reverse("catalog:main_category_detail", kwargs={"main_slug": main_slug})

        subcategories = []
        for child in category.children.all(): # pyright: ignore[reportAttributeAccessIssue]
            if is_persian:
                sub_slug = child.slug_fa or child.slug_en
                sub_name = child.name_fa or child.name_en
            else:
                sub_slug = child.slug_en
                sub_name = child.name_en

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
                "url": main_url,
                "subcategories": subcategories,
            }
        )

    return {
        "header_categories": navigation_categories,
        "catalog_url": reverse("catalog:index"),
    }
