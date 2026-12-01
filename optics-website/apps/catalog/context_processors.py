from django.db.models import Prefetch
from django.utils.functional import SimpleLazyObject

from apps.core.i18n import current_language, localized_reverse

from .models import Category


def _build_navigation(language_code):
    main_categories = (
        Category.objects.filter(active=True, parent__isnull=True)
        .select_related("image")
        .order_by("sort_order", "name_en")
        .prefetch_related(
            Prefetch(
                "children",
                queryset=Category.objects.filter(active=True)
                .select_related("parent", "image")
                .order_by("sort_order", "name_en"),
            )
        )
    )
    return [
        {
            "name": category.get_name(language_code),
            "url": category.get_url(language_code),
            "image": category.image,
            "subcategories": [
                {
                    "name": child.get_name(language_code),
                    "url": child.get_url(language_code),
                    "image": child.image,
                }
                for child in category.children.all()
            ],
        }
        for category in main_categories
    ]


def product_navigation(request):
    """Expose the active catalog hierarchy for the header mega-menu and footer.

    The query runs lazily, only when a template actually reads
    ``header_categories`` (so Wagtail admin pages do not pay for it).
    """
    language_code = current_language(request)
    return {
        "header_categories": SimpleLazyObject(lambda: _build_navigation(language_code)),
        "catalog_url": localized_reverse("catalog:index", language_code),
    }
