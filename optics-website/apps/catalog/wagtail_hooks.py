
from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet

from .models import Category


class CategoryViewSet(SnippetViewSet):
    model = Category

    icon = "folder" # pyright: ignore[reportAssignmentType]
    menu_label = "Categories" # pyright: ignore[reportAssignmentType]
    menu_order = 300 # pyright: ignore[reportAssignmentType]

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
    ] # pyright: ignore[reportAssignmentType]


register_snippet(CategoryViewSet)
