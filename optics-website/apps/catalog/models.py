# ============================================================
# Imports
# ============================================================

from decimal import Decimal, InvalidOperation

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from modelcluster.fields import ParentalKey
from modelcluster.models import ClusterableModel

from wagtail.admin.panels import (
    FieldPanel,
    MultiFieldPanel,
    ObjectList,
    TabbedInterface,
    InlinePanel,
)
from wagtail.fields import RichTextField

from apps.core.i18n import (
    current_language,
    language_codes,
    localized_attr,
    localized_reverse,
    localized_slug,
)


# ============================================================
# CATEGORY MODEL
# ============================================================

class Category(models.Model):

    # --------------------------------------------------------
    # English Content
    # --------------------------------------------------------

    name_en = models.CharField(
        max_length=255,
        verbose_name="English Name",
    )

    slug_en = models.SlugField(
        max_length=255,
        unique=True,
        verbose_name="English Slug",
    )

    description_en = models.TextField(
        blank=True,
        verbose_name="English Description",
    )

    # --------------------------------------------------------
    # Persian Content
    # --------------------------------------------------------

    name_fa = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Persian Name",
    )

    slug_fa = models.SlugField(
        max_length=255,
        blank=True,
        verbose_name="Persian Slug",
    )

    description_fa = models.TextField(
        blank=True,
        verbose_name="Persian Description",
    )

    # --------------------------------------------------------
    # SEO
    # --------------------------------------------------------

    seo_title_en = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="English SEO Title",
    )

    seo_description_en = models.TextField(
        blank=True,
        verbose_name="English SEO Description",
    )

    seo_title_fa = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Persian SEO Title",
    )

    seo_description_fa = models.TextField(
        blank=True,
        verbose_name="Persian SEO Description",
    )

    # --------------------------------------------------------
    # Category Settings
    # --------------------------------------------------------

    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        verbose_name="Category Image",
    )

    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="children",
        verbose_name="Parent Category",
    )

    sort_order = models.PositiveIntegerField(
        default=0,
        verbose_name="Sort Order",
    )

    active = models.BooleanField(
        default=True,
        verbose_name="Active",
    )

    # --------------------------------------------------------
    # Database Configuration
    # --------------------------------------------------------

    class Meta:
        ordering = ["sort_order", "name_en"]

        constraints = [
            models.UniqueConstraint(
                fields=["slug_fa"],
                condition=Q(slug_fa__gt=""),
                name="unique_nonempty_category_slug_fa",
            ),
        ]

        indexes = [
            models.Index(
                fields=["parent", "active", "sort_order"],
                name="catalog_cat_parent_active_idx",
            ),
        ]

        verbose_name = "Category"
        verbose_name_plural = "Categories"

    # --------------------------------------------------------
    # Methods
    # --------------------------------------------------------

    def __str__(self):
        return self.name_en

    @property
    def is_main_category(self):
        return self.parent_id is None # pyright: ignore[reportAttributeAccessIssue]

    @property
    def is_subcategory(self):
        return self.parent_id is not None # pyright: ignore[reportAttributeAccessIssue]

    def get_breadcrumbs(self):
        if self.parent_id: # pyright: ignore[reportAttributeAccessIssue]
            return [self.parent, self]
        return [self]


    # --------------------------------------------------------
    # Localized presentation helpers
    # --------------------------------------------------------

    def get_name(self, language_code=None):
        return localized_attr(self, "name", language_code or current_language())

    def get_description(self, language_code=None):
        return localized_attr(self, "description", language_code or current_language())

    def get_seo_title(self, language_code=None):
        language_code = language_code or current_language()
        return localized_attr(self, "seo_title", language_code) or self.get_name(language_code)

    def get_seo_description(self, language_code=None):
        language_code = language_code or current_language()
        return (
            localized_attr(self, "seo_description", language_code)
            or self.get_description(language_code)
        )

    def get_url(self, language_code=None):
        """Public catalog URL for this category in ``language_code``."""
        language_code = language_code or current_language()
        if self.parent_id:  # pyright: ignore[reportAttributeAccessIssue]
            return localized_reverse(
                "catalog:subcategory_detail",
                language_code,
                main_slug=localized_slug(self.parent, language_code),
                sub_slug=localized_slug(self, language_code),
            )
        return localized_reverse(
            "catalog:main_category_detail",
            language_code,
            main_slug=localized_slug(self, language_code),
        )

    def get_absolute_url(self):
        return self.get_url()

    def get_language_urls(self):
        return {code: self.get_url(code) for code in language_codes()}


    def clean(self):
        super().clean()

        # A category cannot be its own parent.
        if self.parent_id and self.pk == self.parent_id: # pyright: ignore[reportAttributeAccessIssue]
            raise ValidationError({
                "parent": "A category cannot be its own parent."
            })

        # Categories can only have two levels.
        if self.parent and self.parent.parent_id:
            raise ValidationError({
                "parent": "Categories can only have two levels."
            })

        # A main category with children cannot become a subcategory.
        if self.pk and self.parent_id: # pyright: ignore[reportAttributeAccessIssue]
            has_children = Category.objects.filter(
                parent_id=self.pk
            ).exists()

            if has_children:
                raise ValidationError({
                    "parent": "A category with subcategories cannot become a subcategory."
                })


    # --------------------------------------------------------
    # Wagtail Admin Panels
    # --------------------------------------------------------

    panels = [
        MultiFieldPanel(
            [
                FieldPanel("name_en"),
                FieldPanel("slug_en"),
                FieldPanel("description_en"),
            ],
            heading="English",
        ),

        MultiFieldPanel(
            [
                FieldPanel("name_fa"),
                FieldPanel("slug_fa"),
                FieldPanel("description_fa"),
            ],
            heading="Persian",
        ),

        MultiFieldPanel(
            [
                FieldPanel("seo_title_en"),
                FieldPanel("seo_description_en"),
                FieldPanel("seo_title_fa"),
                FieldPanel("seo_description_fa"),
            ],
            heading="SEO",
        ),

        MultiFieldPanel(
            [
                FieldPanel("image"),
                FieldPanel("parent"),
                FieldPanel("sort_order"),
                FieldPanel("active"),
            ],
            heading="Category Settings",
        ),
    ]


# ============================================================
# PRODUCT MODEL
# ============================================================

class Product(ClusterableModel):

    # --------------------------------------------------------
    # Product Identity
    # --------------------------------------------------------

    sku = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="SKU",
        help_text="Stable product identifier. Does not change with language.",
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Category",
    )
    

    # --------------------------------------------------------
    # Primary Image
    # --------------------------------------------------------

    primary_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        verbose_name="Primary Image",
        help_text="Main image displayed in product listings.",
    )

    # --------------------------------------------------------
    # English Content
    # --------------------------------------------------------

    name_en = models.CharField(
        max_length=255,
        verbose_name="English Name",
    )

    slug_en = models.SlugField(
        max_length=255,
        unique=True,
        verbose_name="English Slug",
    )

    short_description_en = models.TextField(
        blank=True,
        verbose_name="English Short Description",
    )

    description_en = RichTextField(
        blank=True,
        verbose_name="English Description",
    )

    # --------------------------------------------------------
    # Persian Content
    # --------------------------------------------------------

    name_fa = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Persian Name",
    )

    slug_fa = models.SlugField(
        max_length=255,
        blank=True,
        verbose_name="Persian Slug",
    )

    short_description_fa = models.TextField(
        blank=True,
        verbose_name="Persian Short Description",
    )

    description_fa = RichTextField(
        blank=True,
        verbose_name="Persian Description",
    )

    # --------------------------------------------------------
    # Catalog Management
    # --------------------------------------------------------

    featured = models.BooleanField(
        default=False,
        verbose_name="Featured Product",
    )

    active = models.BooleanField(
        default=True,
        verbose_name="Active",
    )

    sort_order = models.PositiveIntegerField(
        default=0,
        verbose_name="Sort Order",
    )

    # --------------------------------------------------------
    # SEO
    # --------------------------------------------------------

    seo_title_en = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="English SEO Title",
    )

    seo_description_en = models.TextField(
        blank=True,
        verbose_name="English SEO Description",
    )

    seo_title_fa = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Persian SEO Title",
    )

    seo_description_fa = models.TextField(
        blank=True,
        verbose_name="Persian SEO Description",
    )

    # --------------------------------------------------------
    # Timestamps
    # --------------------------------------------------------

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Updated At",
    )

    # --------------------------------------------------------
    # Database Configuration
    # --------------------------------------------------------

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        ordering = ["sort_order", "name_en"]

        constraints = [
            models.UniqueConstraint(
                fields=["slug_fa"],
                condition=Q(slug_fa__gt=""),
                name="unique_nonempty_product_slug_fa",
            ),
        ]

        indexes = [
            models.Index(
                fields=["category", "active", "sort_order"],
                name="cat_prod_cat_act_idx",
            ),
            models.Index(
                fields=["active", "featured", "sort_order"],
                name="cat_prod_act_feat_idx",
            ),
        ]

        verbose_name = "Product"
        verbose_name_plural = "Products"

    # --------------------------------------------------------
    # Methods
    # --------------------------------------------------------

    def __str__(self):
        return f"{self.sku} — {self.name_en}"

    # --------------------------------------------------------
    # Localized presentation helpers
    # --------------------------------------------------------

    def get_name(self, language_code=None):
        return localized_attr(self, "name", language_code or current_language())

    def get_short_description(self, language_code=None):
        return localized_attr(self, "short_description", language_code or current_language())

    def get_description(self, language_code=None):
        return localized_attr(self, "description", language_code or current_language())

    def get_seo_title(self, language_code=None):
        language_code = language_code or current_language()
        return localized_attr(self, "seo_title", language_code) or self.get_name(language_code)

    def get_seo_description(self, language_code=None):
        language_code = language_code or current_language()
        return (
            localized_attr(self, "seo_description", language_code)
            or self.get_short_description(language_code)
        )

    @property
    def has_public_url(self):
        """Product pages live under a subcategory (``main/sub/product``)."""
        return bool(self.category_id and self.category.parent_id)  # pyright: ignore[reportAttributeAccessIssue]

    def get_url(self, language_code=None):
        """Public product URL, or ``None`` when the product sits in a main category."""
        language_code = language_code or current_language()
        if not self.has_public_url:
            return None
        category = self.category
        return localized_reverse(
            "catalog:product_detail",
            language_code,
            main_slug=localized_slug(category.parent, language_code),
            sub_slug=localized_slug(category, language_code),
            product_slug=localized_slug(self, language_code),
        )

    def get_absolute_url(self):
        return self.get_url()

    def get_language_urls(self):
        return {code: self.get_url(code) for code in language_codes()}


    # --------------------------------------------------------
    # Wagtail Admin Panels
    # --------------------------------------------------------

    panels = [
        ObjectList(
            [
                MultiFieldPanel(
                    [
                        FieldPanel("sku"),
                        FieldPanel("category"),
                    ],
                    heading="Product Identity",
                ),

                MultiFieldPanel(
                    [
                        FieldPanel("featured"),
                        FieldPanel("active"),
                        FieldPanel("sort_order"),
                    ],
                    heading="Catalog Management",
                ),
            ],
            heading="General",
        ),

        ObjectList(
            [
                FieldPanel("name_en"),
                FieldPanel("slug_en"),
                FieldPanel("short_description_en"),
                FieldPanel("description_en"),
            ],
            heading="English",
        ),

        ObjectList(
            [
                FieldPanel("name_fa"),
                FieldPanel("slug_fa"),
                FieldPanel("short_description_fa"),
                FieldPanel("description_fa"),
            ],
            heading="Persian",
        ),

        ObjectList(
            [
                MultiFieldPanel(
                    [
                        FieldPanel("seo_title_en"),
                        FieldPanel("seo_description_en"),
                    ],
                    heading="English SEO",
                ),

                MultiFieldPanel(
                    [
                        FieldPanel("seo_title_fa"),
                        FieldPanel("seo_description_fa"),
                    ],
                    heading="Persian SEO",
                ),
            ],
            heading="SEO",
        ),

        ObjectList(
            [
                InlinePanel(
                    "specifications",
                    label="Technical Specification",
                    min_num=0,
                ),
            ],
            heading="Specifications",
        ),

        ObjectList(
            [
                FieldPanel("primary_image"),

                InlinePanel(
                    "images",
                    label="Additional Image",
                    min_num=0,
                ),
            ],
            heading="Images",
        ),

        ObjectList(
            [
                FieldPanel("created_at", read_only=True),
                FieldPanel("updated_at", read_only=True),
            ],
            heading="System",
        ),
    ]

    edit_handler = TabbedInterface(panels)


# ============================================================
# PRODUCT ADDITIONAL IMAGES
# ============================================================

class ProductImage(models.Model):

    # --------------------------------------------------------
    # Product Relationship
    # --------------------------------------------------------

    product = ParentalKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Product",
    )

    # --------------------------------------------------------
    # Image
    # --------------------------------------------------------

    image = models.ForeignKey(
        "wagtailimages.Image",
        on_delete=models.PROTECT,
        related_name="+",
        verbose_name="Image",
    )

    # --------------------------------------------------------
    # Bilingual Captions
    # --------------------------------------------------------

    caption_en = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="English Caption",
    )

    caption_fa = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Persian Caption",
    )

    # --------------------------------------------------------
    # Display Ordering
    # --------------------------------------------------------

    sort_order = models.PositiveIntegerField(
        default=0,
        verbose_name="Sort Order",
    )

    # --------------------------------------------------------
    # Database Configuration
    # --------------------------------------------------------

    class Meta:
        ordering = ["sort_order", "id"]

        verbose_name = "Additional Product Image"
        verbose_name_plural = "Additional Product Images"

    # --------------------------------------------------------
    # Methods
    # --------------------------------------------------------

    def __str__(self):
        return f"{self.product.sku} - Image {self.pk}"

    def get_caption(self, language_code=None):
        return localized_attr(self, "caption", language_code or current_language())

    # --------------------------------------------------------
    # Wagtail Admin Panels
    # --------------------------------------------------------

    panels = [
        FieldPanel("image"),
        FieldPanel("caption_en"),
        FieldPanel("caption_fa"),
        FieldPanel("sort_order"),
    ]


# ============================================================
# TECHNICAL SPECIFICATIONS
# ============================================================


# ============================================================
# SPECIFICATION DEFINITION
# ============================================================

class SpecificationDefinition(models.Model):

    # --------------------------------------------------------
    # Value Types
    # --------------------------------------------------------

    class ValueType(models.TextChoices):
        TEXT = "text", "Text"
        INTEGER = "integer", "Integer"
        DECIMAL = "decimal", "Decimal"
        BOOLEAN = "boolean", "Boolean"

    # --------------------------------------------------------
    # Names
    # --------------------------------------------------------

    name = models.CharField(
        max_length=150,
        verbose_name="English Name",
    )

    name_fa = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Persian Name",
    )

    slug = models.SlugField(
        max_length=150,
        unique=True,
    )

    # --------------------------------------------------------
    # Description
    # --------------------------------------------------------

    description = models.TextField(
        blank=True,
    )

    description_fa = models.TextField(
        blank=True,
    )

    # --------------------------------------------------------
    # Settings
    # --------------------------------------------------------

    unit = models.CharField(
        max_length=50,
        blank=True,
        help_text="Examples: nm, mW, mm, mrad, Hz.",
    )

    value_type = models.CharField(
        max_length=20,
        choices=ValueType.choices,
        default=ValueType.TEXT,
    )

    # --------------------------------------------------------
    # Configuration
    # --------------------------------------------------------

    class Meta:
        ordering = ["name"]
        verbose_name = "Specification Definition"
        verbose_name_plural = "Specification Definitions"

    # --------------------------------------------------------
    # Methods
    # --------------------------------------------------------

    def get_name(self, language_code=None):
        language_code = language_code or current_language()
        if language_code == "fa":
            return self.name_fa or self.name
        return self.name or self.name_fa

    def __str__(self):
        if self.unit:
            return f"{self.name} ({self.unit})"

        return self.name


# ============================================================
# PRODUCT SPECIFICATION
# ============================================================

class ProductSpecification(models.Model):

    # --------------------------------------------------------
    # Relationships
    # --------------------------------------------------------

    product = ParentalKey(
        Product,
        on_delete=models.CASCADE,
        related_name="specifications",
    )

    definition = models.ForeignKey(
        SpecificationDefinition,
        on_delete=models.PROTECT,
        related_name="product_values",
        verbose_name="Specification",
    )

    # --------------------------------------------------------
    # Value
    # --------------------------------------------------------

    value = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Value",
    )

    # --------------------------------------------------------
    # Configuration
    # --------------------------------------------------------

    class Meta:
        ordering = ["definition__name"]

        constraints = [
            models.UniqueConstraint(
                fields=["product", "definition"],
                name="unique_product_specification",
            ),
        ]

        verbose_name = "Product Specification"
        verbose_name_plural = "Product Specifications"

    # --------------------------------------------------------
    # Methods
    # --------------------------------------------------------

    def __str__(self):
        return f"{self.product} — {self.definition}: {self.value}"

    # --------------------------------------------------------
    # Validation
    # --------------------------------------------------------

    def clean(self):
        super().clean()

        if not self.definition_id: # pyright: ignore[reportAttributeAccessIssue]
            return

        value = (self.value or "").strip()
        if not value:
            return

        value_type = self.definition.value_type

        if value_type == SpecificationDefinition.ValueType.INTEGER:
            try:
                int(value)
            except (TypeError, ValueError):
                raise ValidationError({
                    "value": "Enter a valid integer."
                })

        elif value_type == SpecificationDefinition.ValueType.DECIMAL:
            try:
                number = Decimal(value)
                if not number.is_finite():
                    raise InvalidOperation
            except (InvalidOperation, ValueError):
                raise ValidationError({
                    "value": "Enter a valid decimal number."
                })

        elif value_type == SpecificationDefinition.ValueType.BOOLEAN:
            if value.lower() not in ("true", "false"):
                raise ValidationError({
                    "value": "Enter True or False."
                })