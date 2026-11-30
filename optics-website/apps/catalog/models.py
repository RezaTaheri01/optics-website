
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.images import get_image_model_string


class Category(models.Model):
    # ==================================================
    # English Content
    # ==================================================

    name_en = models.CharField(
        max_length=150,
        verbose_name="English Name",
    )

    slug_en = models.SlugField(
        max_length=180,
        unique=True,
        verbose_name="English Slug",
    )

    description_en = models.TextField(
        blank=True,
        verbose_name="English Description",
    )

    # ==================================================
    # Persian Content
    # ==================================================

    name_fa = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Persian Name",
    )

    slug_fa = models.SlugField(
        max_length=180,
        blank=True,
        verbose_name="Persian Slug",
    )

    description_fa = models.TextField(
        blank=True,
        verbose_name="Persian Description",
    )

    # ==================================================
    # Image
    # ==================================================

    image = models.ForeignKey(
        get_image_model_string(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
    )

    # ==================================================
    # Hierarchy
    # ==================================================

    parent = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="children",
    )

    # ==================================================
    # Catalog Management
    # ==================================================

    sort_order = models.PositiveIntegerField(
        default=0,
    )

    active = models.BooleanField(
        default=True,
    )

    # ==================================================
    # Meta
    # ==================================================

    class Meta:
        ordering = [
            "sort_order",
            "name_en",
        ]

        constraints = [
            models.UniqueConstraint(
                fields=["slug_fa"],
                condition=~Q(slug_fa=""),
                name="unique_nonempty_category_slug_fa",
            ),
        ]

        verbose_name = "Category"
        verbose_name_plural = "Categories"

    # ==================================================
    # Validation
    # ==================================================

    def clean(self):
        super().clean()

        parent = self.parent

        # Main category: no parent.
        if parent is None:
            return

        # A category cannot be its own parent.
        if parent == self:
            raise ValidationError(
                {
                    "parent": (
                        "A category cannot be its own parent."
                    )
                }
            )

        # Only main categories can be parents.
        # A parent that already has a parent is a subcategory.
        if parent.parent is not None:
            raise ValidationError(
                {
                    "parent": (
                        "A subcategory cannot be used as a parent. "
                        "Only main categories are allowed."
                    )
                }
            )

        # A main category that already has children
        # cannot become a subcategory.
        if self.pk and Category.objects.filter(parent=self).exists():
            raise ValidationError(
                {
                    "parent": (
                        "A main category with subcategories "
                        "cannot become a subcategory."
                    )
                }
            )

    # ==================================================
    # Display
    # ==================================================

    def __str__(self):
        return self.name_en

    # ==================================================
    # Hierarchy Helpers
    # ==================================================

    @property
    def is_main_category(self):
        return self.parent is None

    @property
    def is_subcategory(self):
        return self.parent is not None

    def get_breadcrumbs(self):
        parent = self.parent

        if parent is not None:
            return [parent, self]

        return [self]

    # ==================================================
    # Wagtail Admin Panels
    # ==================================================

    panels = [
        MultiFieldPanel(
            [
                FieldPanel("name_en"),
                FieldPanel("slug_en"),
                FieldPanel("description_en"),
            ],
            heading="English Content",
        ),

        MultiFieldPanel(
            [
                FieldPanel("name_fa"),
                FieldPanel("slug_fa"),
                FieldPanel("description_fa"),
            ],
            heading="Persian Content",
        ),

        MultiFieldPanel(
            [
                FieldPanel("image"),
            ],
            heading="Category Image",
        ),

        MultiFieldPanel(
            [
                FieldPanel("parent"),
                FieldPanel("sort_order"),
                FieldPanel("active"),
            ],
            heading="Category Structure",
        ),
    ]
