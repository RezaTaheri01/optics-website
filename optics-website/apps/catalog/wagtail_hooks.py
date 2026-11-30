from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet

from .models import Category, Product


# ==================================================
# Category Admin
# ==================================================

class CategoryViewSet(SnippetViewSet):
    model = Category

    icon = "folder"  # pyright: ignore[reportAssignmentType]
    menu_label = "Categories"  # pyright: ignore[reportAssignmentType]
    menu_order = 300  # pyright: ignore[reportAssignmentType]

    list_display = [
        "name_en",
        "parent",
        "active",
        "sort_order",
    ]

    list_filter = [
        "active",
        "parent",
    ]

    search_fields = [
        "name_en",
        "name_fa",
        "slug_en",
        "slug_fa",
    ]  # pyright: ignore[reportAssignmentType]


register_snippet(CategoryViewSet)


# ==================================================
# Product Admin
# ==================================================

class ProductViewSet(SnippetViewSet):
    model = Product

    icon = "tag"  # pyright: ignore[reportAssignmentType]
    menu_label = "Products"  # pyright: ignore[reportAssignmentType]
    menu_order = 310  # pyright: ignore[reportAssignmentType]

    list_display = [
        "sku",
        "name_en",
        "category",
        "featured",
        "active",
        "sort_order",
    ]

    list_filter = [
        "category",
        "featured",
        "active",
    ]

    search_fields = [
        "sku",
        "name_en",
        "name_fa",
        "slug_en",
        "slug_fa",
    ]  # pyright: ignore[reportAssignmentType]


register_snippet(ProductViewSet)