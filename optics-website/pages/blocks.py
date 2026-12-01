

from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock
from wagtail.snippets.blocks import SnippetChooserBlock

from apps.catalog.models import Category, Product
from apps.core.i18n import current_language


class CatalogSnippetChooserBlock(SnippetChooserBlock):
    """Choose an existing catalog snippet while remaining compatible with old showcase data."""

    legacy_name_field = "name_en"
    legacy_name_keys = ("name", "title")
    legacy_image_field = None

    def _resolve_legacy_value(self, value):
        """Resolve old showcase dictionaries to an existing catalog object."""
        if not isinstance(value, dict):
            return value

        name = next(
            (value.get(key) for key in self.legacy_name_keys if value.get(key)),
            None,
        )
        image_id = value.get("image")

        queryset = self.target_model.objects.all()
        if name:
            obj = queryset.filter(**{self.legacy_name_field: name}).first()
            if obj is not None:
                return obj

        if image_id and self.legacy_image_field:
            obj = queryset.filter(**{self.legacy_image_field: image_id}).first()
            if obj is not None:
                return obj

        # Old showcase entries may be empty placeholders. Treat them as an
        # empty chooser rather than passing the dictionary to ModelChoiceField.
        return None

    def to_python(self, value):
        return super().to_python(self._resolve_legacy_value(value))

    def value_for_form(self, value):
        return super().value_for_form(self._resolve_legacy_value(value))

    def get_form_state(self, value):
        return super().get_form_state(self._resolve_legacy_value(value))

    def bulk_to_python(self, values):
        # Wagtail 8.1 normally resolves chooser values in bulk. Legacy showcase
        # dictionaries are not primary keys, so resolve those individually.
        if any(isinstance(value, dict) for value in values):
            return [self.to_python(value) for value in values]
        return super().bulk_to_python(values)


class CategoryChooserBlock(CatalogSnippetChooserBlock):
    legacy_image_field = "image_id"

    def __init__(self, *args, **kwargs):
        super().__init__(Category, *args, **kwargs)


class ProductChooserBlock(CatalogSnippetChooserBlock):
    legacy_image_field = "primary_image_id"

    def __init__(self, *args, **kwargs):
        super().__init__(Product, *args, **kwargs)


# ==================================================
# Reusable CTA Link Block
# ==================================================

class CTALinkBlock(blocks.StructBlock):
    label = blocks.CharBlock(
        max_length=50,
        help_text="Text displayed on the button.",
    )

    url = blocks.URLBlock(
        help_text="Destination URL for the button.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Call-to-action link"
        help_text = "A reusable button/link with a label and destination."


# ==================================================
# Hero Block
# ==================================================

class HeroBlock(blocks.StructBlock):
    eyebrow = blocks.CharBlock(
        max_length=100,
        required=False,
        help_text="Small introductory text above the main heading.",
    )

    heading = blocks.CharBlock(
        max_length=200,
        help_text="Main heading of the hero section.",
    )

    description = blocks.TextBlock(
        required=False,
        help_text="Short introductory description below the heading.",
    )

    image = ImageChooserBlock(
        required=False,
        help_text="Optional hero image.",
    )

    primary_cta = CTALinkBlock(
        required=False,
        help_text="Main action button.",
    )

    secondary_cta = CTALinkBlock(
        required=False,
        help_text="Secondary action button.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Hero section"
        icon = "image"
        template = "pages/blocks/hero_block.html"
        help_text = "A prominent introductory section with heading, image and actions."


# ==================================================
# Rich Text Block
# ==================================================

class RichTextBlock(blocks.RichTextBlock):
    """
    Rich text content block for editorial content.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault(
            "features",
            [
                "h2",
                "h3",
                "bold",
                "italic",
                "link",
                "ul",
                "ol",
            ],
        )
        super().__init__(*args, **kwargs)

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Rich text content"
        icon = "doc-full"
        template = "pages/blocks/rich_text_block.html"
        help_text = (
            "Formatted text including headings, paragraphs, "
            "links, and lists."
        )



# ==================================================
# Image and Text Block
# ==================================================

class ImageTextBlock(blocks.StructBlock):
    image = ImageChooserBlock(
        help_text="Image used in this section.",
    )

    heading = blocks.CharBlock(
        max_length=200,
        help_text="Heading for this section.",
    )

    content = RichTextBlock(
        help_text="Text content displayed alongside the image.",
    )

    image_position = blocks.ChoiceBlock(
        choices=[
            ("left", "Image on the left"),
            ("right", "Image on the right"),
        ],
        default="left",
        help_text="Choose which side the image appears on.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Image and text section"
        icon = "image"
        template = "pages/blocks/image_text_block.html"
        help_text = "A reusable section combining an image and text."

# ==================================================
# Category Showcase Block
# ==================================================

class CategoryShowcaseBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        help_text="Heading displayed above the category showcase.",
    )

    introduction = blocks.TextBlock(
        required=False,
        help_text="Optional introductory text for this section.",
    )

    categories = blocks.ListBlock(
        CategoryChooserBlock(
            help_text="Choose an existing catalog category. Categories are managed under Catalog → Categories.",
        ),
        min_num=2,
        max_num=8,
        help_text="Choose between 2 and 8 existing catalog categories.",
    )

    def get_context(self, value, parent_context=None):
        """Pre-resolve localized names/URLs; skip deleted or inactive categories."""
        context = super().get_context(value, parent_context=parent_context)
        request = (parent_context or {}).get("request")
        language_code = current_language(request)
        items = []
        for category in value.get("categories") or []:
            if not isinstance(category, Category) or not category.active:
                continue
            if category.parent_id and not category.parent.active:
                continue
            items.append(
                {
                    "name": category.get_name(language_code),
                    "description": category.get_description(language_code),
                    "url": category.get_url(language_code),
                    "image": category.image,
                    "parent_name": category.parent.get_name(language_code)
                    if category.parent_id
                    else "",
                }
            )
        context["items"] = items
        return context

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Category showcase"
        icon = "folder-open-inverse"
        template = "pages/blocks/category_showcase_block.html"
        help_text = "Showcase existing catalog categories. No new categories are created here."


# ==================================================
# Product Showcase Block
# ==================================================

class ProductShowcaseBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        help_text="Heading displayed above the product showcase.",
    )

    introduction = blocks.TextBlock(
        required=False,
        help_text="Optional introductory text.",
    )

    products = blocks.ListBlock(
        ProductChooserBlock(
            help_text="Choose an existing catalog product. Products are managed under Catalog → Products.",
        ),
        min_num=2,
        max_num=6,
        help_text="Choose between 2 and 6 existing catalog products.",
    )

    def get_context(self, value, parent_context=None):
        """Pre-resolve localized names/URLs; skip deleted or inactive products."""
        context = super().get_context(value, parent_context=parent_context)
        request = (parent_context or {}).get("request")
        language_code = current_language(request)
        items = []
        for product in value.get("products") or []:
            if not isinstance(product, Product) or not product.active:
                continue
            category = product.category
            if not category.active or (category.parent_id and not category.parent.active):
                continue
            items.append(
                {
                    "name": product.get_name(language_code),
                    "description": product.get_short_description(language_code),
                    "sku": product.sku,
                    "image": product.primary_image,
                    "url": product.get_url(language_code) or category.get_url(language_code),
                    "category_name": category.get_name(language_code),
                }
            )
        context["items"] = items
        return context

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Product showcase"
        icon = "list-ul"
        template = "pages/blocks/product_showcase_block.html"
        help_text = "Showcase existing catalog products. No new products are created here."


# ==================================================
# Partnership Item Block
# ==================================================

class PartnershipItemBlock(blocks.StructBlock):
    logo = ImageChooserBlock(
        help_text="Partner or manufacturer logo.",
    )

    name = blocks.CharBlock(
        max_length=150,
        help_text="Partner or manufacturer name.",
    )

    description = blocks.TextBlock(
        required=False,
        help_text="Optional short description of the partnership.",
    )

    website_url = blocks.URLBlock(
        required=False,
        help_text="Optional external website of the partner.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Partner"
        icon = "user"
        help_text = "A partner or manufacturer entry."


# ==================================================
# Partnership Block
# ==================================================

class PartnershipBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        help_text="Heading displayed above the partner logos.",
    )

    introduction = blocks.TextBlock(
        required=False,
        help_text="Optional introduction to your partnerships.",
    )

    partners = blocks.ListBlock(
        PartnershipItemBlock(),
        min_num=1,
        max_num=12,
        help_text="Add between 1 and 12 partners.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Partnership showcase"
        icon = "group"
        template = "pages/blocks/partnership_block.html"
        help_text = "Showcase manufacturers, suppliers and partners."



# ==================================================
# Application Item Block
# ==================================================

class ApplicationItemBlock(blocks.StructBlock):
    image = ImageChooserBlock(
        help_text="Image representing this application area.",
    )

    title = blocks.CharBlock(
        max_length=150,
        help_text="Application area title.",
    )

    description = blocks.TextBlock(
        required=False,
        help_text="Short description of this application.",
    )

    link_label = blocks.CharBlock(
        max_length=50,
        required=False,
        help_text="Optional link text.",
    )

    link_url = blocks.CharBlock(
        max_length=255,
        required=False,
        help_text="Optional destination path or URL.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Application card"
        icon = "image"
        help_text = "An application area card."


# ==================================================
# Application Showcase Block
# ==================================================

class ApplicationBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        help_text="Heading displayed above the applications.",
    )

    introduction = blocks.TextBlock(
        required=False,
        help_text="Optional introduction to application areas.",
    )

    applications = blocks.ListBlock(
        ApplicationItemBlock(),
        min_num=1,
        max_num=8,
        help_text="Add between 1 and 8 application areas.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Applications showcase"
        icon = "list-ul"
        template = "pages/blocks/application_block.html"
        help_text = "Showcase scientific and industrial application areas."



# ==================================================
# Statistic Item Block
# ==================================================

class StatisticItemBlock(blocks.StructBlock):
    value = blocks.CharBlock(
        max_length=30,
        help_text="Statistic value, e.g. 15+, 500, or 98%.",
    )

    label = blocks.CharBlock(
        max_length=100,
        help_text="Short label describing the statistic.",
    )

    description = blocks.CharBlock(
        max_length=200,
        required=False,
        help_text="Optional supporting text.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Statistic"
        icon = "bold"
        help_text = "A single company statistic."


# ==================================================
# Statistics Block
# ==================================================

class StatisticsBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        required=False,
        help_text="Optional heading above the statistics.",
    )

    statistics = blocks.ListBlock(
        StatisticItemBlock(),
        min_num=2,
        max_num=6,
        help_text="Add between 2 and 6 statistics.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Statistics"
        icon = "plus-inverse"
        template = "pages/blocks/statistics_block.html"
        help_text = "Display company statistics and numerical highlights."



# ==================================================
# Logo Item Block
# ==================================================

class LogoItemBlock(blocks.StructBlock):
    logo = ImageChooserBlock(
        help_text="Logo image. SVG or transparent PNG is preferred where supported.",
    )

    name = blocks.CharBlock(
        max_length=150,
        help_text="Company or organization name. Used as accessible text.",
    )

    website_url = blocks.URLBlock(
        required=False,
        help_text="Optional external website.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Logo"
        icon = "image"
        help_text = "A logo entry for the logo grid."


# ==================================================
# Logo Grid Block
# ==================================================

class LogoGridBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        required=False,
        help_text="Optional heading above the logos.",
    )

    introduction = blocks.TextBlock(
        required=False,
        help_text="Optional introduction.",
    )

    logos = blocks.ListBlock(
        LogoItemBlock(),
        min_num=2,
        max_num=16,
        help_text="Add between 2 and 16 logos.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Logo grid"
        icon = "grip"
        template = "pages/blocks/logo_grid_block.html"
        help_text = "Display a grid of manufacturer or partner logos."



# ==================================================
# Call To Action Block
# ==================================================

class CallToActionBlock(blocks.StructBlock):
    eyebrow = blocks.CharBlock(
        max_length=100,
        required=False,
        help_text="Optional small text above the heading.",
    )

    heading = blocks.CharBlock(
        max_length=200,
        help_text="Main CTA heading.",
    )

    description = blocks.TextBlock(
        required=False,
        help_text="Optional supporting text.",
    )

    primary_cta = CTALinkBlock(
        help_text="Main action button.",
    )

    secondary_cta = CTALinkBlock(
        required=False,
        help_text="Optional secondary action button.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Call to action"
        icon = "mail"
        template = "pages/blocks/call_to_action_block.html"
        help_text = "A section encouraging visitors to take action."



# ==================================================
# Quote Request CTA Block
# ==================================================

class QuoteRequestCTABlock(blocks.StructBlock):
    eyebrow = blocks.CharBlock(
        max_length=100,
        required=False,
        help_text="Optional small text above the heading.",
    )

    heading = blocks.CharBlock(
        max_length=200,
        default="Request a quotation",
        help_text="Heading encouraging visitors to request a quote.",
    )

    description = blocks.TextBlock(
        required=False,
        help_text="Explain how your team can help with pricing or product selection.",
    )

    button_label = blocks.CharBlock(
        max_length=50,
        default="Request a quotation",
        help_text="Text displayed on the quotation button.",
    )

    button_url = blocks.CharBlock(
        max_length=255,
        help_text="Destination path or URL for the quotation request.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Quotation request"
        icon = "form"
        template = "pages/blocks/quote_request_cta.html"
        help_text = "Encourage visitors to request a product or solution quotation."


# ==================================================
# Page Content Stream
# ==================================================

class PageContentBlock(blocks.StreamBlock):
    hero = HeroBlock()
    rich_text = RichTextBlock()
    image_text = ImageTextBlock()
    category_showcase = CategoryShowcaseBlock()
    product_showcase = ProductShowcaseBlock()
    partnership = PartnershipBlock()
    applications = ApplicationBlock()
    statistics = StatisticsBlock()
    logo_grid = LogoGridBlock()
    call_to_action = CallToActionBlock()
    quote_request = QuoteRequestCTABlock()

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Page content"
        help_text = "Build a page by adding, rearranging, and configuring reusable sections."