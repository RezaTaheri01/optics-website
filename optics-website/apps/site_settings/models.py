from django.db import models

from wagtail import blocks
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting
from wagtail.fields import StreamField
from wagtail.images import get_image_model_string
from wagtail.images.blocks import ImageChooserBlock
from wagtail.blocks.struct_block import StructBlockValidationError
from django.core.exceptions import ValidationError


# ==================================================
# Reusable Blocks
# ==================================================


class SocialLinkBlock(blocks.StructBlock):
    label_en = blocks.CharBlock(
        max_length=100,
        label="English Label",
    )

    label_fa = blocks.CharBlock(
        max_length=100,
        required=False,
        label="Persian Label",
    )

    url = blocks.URLBlock(
        label="Social Profile URL",
    )

    icon_name = blocks.CharBlock(
        max_length=100,
        required=False,
        help_text="Example: linkedin, instagram, telegram.",
    )

    custom_icon = ImageChooserBlock(
        required=False,
        help_text="Optional custom icon. Takes priority over icon identifier.",
    )

class FooterLinkBlock(blocks.StructBlock):
    label_en = blocks.CharBlock(
        max_length=100,
        label="English Label",
    )

    label_fa = blocks.CharBlock(
        max_length=100,
        required=False,
        label="Persian Label",
    )

    page = blocks.PageChooserBlock(
        required=False,
        label="Internal Page",
    )

    route = blocks.CharBlock(
        required=False,
        label="Internal Django Route",
        help_text="Example: catalog:index",
    )

    url = blocks.URLBlock(
        required=False,
        label="External URL",
    )

    enabled = blocks.BooleanBlock(
        required=False,
        default=True,
    )

    def clean(self, value):
        cleaned_data = super().clean(value)

        page = cleaned_data.get("page")
        route = cleaned_data.get("route")
        url = cleaned_data.get("url")

        selected_links = [
            bool(page),
            bool(route),
            bool(url),
        ]

        if sum(selected_links) > 1:
            raise StructBlockValidationError(
                block_errors={
                    "page": ValidationError(
                        "Choose only one link type."
                    ),
                    "route": ValidationError(
                        "Choose only one link type."
                    ),
                    "url": ValidationError(
                        "Choose only one link type."
                    ),
                }
            )

        if not any(selected_links):
            raise StructBlockValidationError(
                block_errors={
                    "page": ValidationError(
                        "Choose an internal page, internal route, or external URL."
                    ),
                }
            )

        return cleaned_data

class NavigationItemBlock(blocks.StructBlock):
    """
    Generic navigation item.

    Products is intentionally excluded because its menu
    will be generated from the catalog Category model.
    """

    def clean(self, value):
        cleaned_data = super().clean(value)

        page = cleaned_data.get("page")
        url = cleaned_data.get("url")

        if page and url:
            raise StructBlockValidationError(
                block_errors={
                    "page": ValidationError(
                        "Choose either an internal page or an external URL, not both."
                    ),
                    "url": ValidationError(
                        "Choose either an internal page or an external URL, not both."
                    ),
                }
            )

        if not page and not url:
            raise StructBlockValidationError(
                block_errors={
                    "page": ValidationError(
                        "Choose an internal page or provide an external URL."
                    ),
                }
            )

        return cleaned_data

    label_en = blocks.CharBlock(
        max_length=100,
        label="English Label",
    )

    label_fa = blocks.CharBlock(
        max_length=100,
        required=False,
        label="Persian Label",
    )

    page = blocks.PageChooserBlock(
        required=False,
        label="Internal Page",
    )

    url = blocks.URLBlock(
        required=False,
        label="External URL",
    )

    enabled = blocks.BooleanBlock(
        required=False,
        default=True,
    )


# ==================================================
# Site Settings
# ==================================================


@register_setting
class SiteSettings(BaseSiteSetting):
    # --------------------------------------------------
    # Company Information
    # --------------------------------------------------

    company_name_en = models.CharField(max_length=255, blank=True)
    company_name_fa = models.CharField(max_length=255, blank=True)

    legal_name_en = models.CharField(max_length=255, blank=True)
    legal_name_fa = models.CharField(max_length=255, blank=True)

    logo = models.ForeignKey(
        get_image_model_string(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
    )

    favicon = models.ForeignKey(
        get_image_model_string(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
    )

    company_description_en = models.TextField(blank=True)
    company_description_fa = models.TextField(blank=True)

    # --------------------------------------------------
    # Contact Information
    # --------------------------------------------------

    mobile_phone = models.CharField(max_length=50, blank=True)
    telephone = models.CharField(max_length=50, blank=True)

    email = models.EmailField(blank=True)
    quotation_email = models.EmailField(blank=True)

    address_en = models.TextField(blank=True)
    address_fa = models.TextField(blank=True)

    working_hours_en = models.CharField(max_length=255, blank=True)
    working_hours_fa = models.CharField(max_length=255, blank=True)

    latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True,
    )

    longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True,
    )

    # --------------------------------------------------
    # Social Media
    # --------------------------------------------------

    social_links = StreamField(
        [
            ("social_link", SocialLinkBlock()),
        ],
        blank=True,
        use_json_field=True,
    )

    # --------------------------------------------------
    # Main Navigation
    # --------------------------------------------------

    main_navigation = StreamField(
        [
            ("navigation_item", NavigationItemBlock()),
        ],
        blank=True,
        use_json_field=True,
    )

    # --------------------------------------------------
    # Default SEO
    # --------------------------------------------------

    seo_title_en = models.CharField(max_length=255, blank=True)
    seo_title_fa = models.CharField(max_length=255, blank=True)

    seo_description_en = models.TextField(blank=True)
    seo_description_fa = models.TextField(blank=True)

    seo_image = models.ForeignKey(
        get_image_model_string(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
    )

    # --------------------------------------------------
    # Footer
    # --------------------------------------------------

    footer_description_en = models.TextField(blank=True)
    footer_description_fa = models.TextField(blank=True)

    footer_links = StreamField(
        [
            ("footer_link", FooterLinkBlock()),
        ],
        blank=True,
        use_json_field=True,
    )

    copyright_en = models.CharField(max_length=255, blank=True)
    copyright_fa = models.CharField(max_length=255, blank=True)

    # --------------------------------------------------
    # Wagtail Admin Panels
    # --------------------------------------------------

    panels = [
        MultiFieldPanel(
            [
                FieldPanel("company_name_en"),
                FieldPanel("company_name_fa"),
                FieldPanel("legal_name_en"),
                FieldPanel("legal_name_fa"),
                FieldPanel("logo"),
                FieldPanel("favicon"),
                FieldPanel("company_description_en"),
                FieldPanel("company_description_fa"),
            ],
            heading="Company Information",
        ),
        MultiFieldPanel(
            [
                FieldPanel("mobile_phone"),
                FieldPanel("telephone"),
                FieldPanel("email"),
                FieldPanel("quotation_email"),
                FieldPanel("address_en"),
                FieldPanel("address_fa"),
                FieldPanel("working_hours_en"),
                FieldPanel("working_hours_fa"),
                FieldPanel("latitude"),
                FieldPanel("longitude"),
            ],
            heading="Contact Information",
        ),
        MultiFieldPanel(
            [
                FieldPanel("social_links"),
            ],
            heading="Social Media",
        ),
        MultiFieldPanel(
            [
                FieldPanel("main_navigation"),
            ],
            heading="Main Navigation",
        ),
        MultiFieldPanel(
            [
                FieldPanel("seo_title_en"),
                FieldPanel("seo_title_fa"),
                FieldPanel("seo_description_en"),
                FieldPanel("seo_description_fa"),
                FieldPanel("seo_image"),
            ],
            heading="Default SEO",
        ),
        MultiFieldPanel(
            [
                FieldPanel("footer_description_en"),
                FieldPanel("footer_description_fa"),
                FieldPanel("footer_links"),
                FieldPanel("copyright_en"),
                FieldPanel("copyright_fa"),
            ],
            heading="Footer",
        ),
    ]
