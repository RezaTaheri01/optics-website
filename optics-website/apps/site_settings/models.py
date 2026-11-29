
from django.db import models

from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting
from wagtail.fields import StreamField
from wagtail.images import get_image_model_string
from wagtail.images.blocks import ImageChooserBlock
from wagtail import blocks


class SocialLinkBlock(blocks.StructBlock):
    label_en = blocks.CharBlock(
        max_length=100,
        required=True,
        label="English Label",
    )

    label_fa = blocks.CharBlock(
        max_length=100,
        required=False,
        label="Persian Label",
    )

    url = blocks.URLBlock(
        required=True,
        label="Social Profile URL",
    )

    icon_name = blocks.CharBlock(
        max_length=100,
        required=False,
        help_text="Icon identifier, for example: linkedin, instagram, telegram.",
    )

    custom_icon = ImageChooserBlock(
        required=False,
        help_text="Optional uploaded custom icon. Takes priority over the icon identifier.",
    )


class FooterLinkBlock(blocks.StructBlock):
    label_en = blocks.CharBlock(
        max_length=100,
        required=True,
        label="English Label",
    )

    label_fa = blocks.CharBlock(
        max_length=100,
        required=False,
        label="Persian Label",
    )

    url = blocks.URLBlock(
        required=True,
        label="Link URL",
    )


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

    mobile_phone = models.CharField(
        max_length=50,
        blank=True,
        help_text="Mobile phone number, preferably with international country code.",
    )

    telephone = models.CharField(
        max_length=50,
        blank=True,
        help_text="Fixed-line telephone number.",
    )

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
