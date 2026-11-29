

from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock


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
# Category Card Block
# ==================================================

class CategoryCardBlock(blocks.StructBlock):
    image = ImageChooserBlock(
        help_text="Image representing this product category.",
    )

    title = blocks.CharBlock(
        max_length=100,
        help_text="Category name.",
    )

    description = blocks.TextBlock(
        required=False,
        help_text="Short description of this category.",
    )

    link_label = blocks.CharBlock(
        max_length=50,
        required=False,
        help_text="Optional link or button text.",
    )

    link_url = blocks.CharBlock(
        max_length=255,
        required=False,
        help_text="Optional destination path or URL.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Category card"
        icon = "folder"
        help_text = "A card representing a product category."


# ==================================================
# Category Showcase Block
# ==================================================

class CategoryShowcaseBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        help_text="Heading displayed above the category cards.",
    )

    introduction = blocks.TextBlock(
        required=False,
        help_text="Optional introductory text for this section.",
    )

    categories = blocks.ListBlock(
        CategoryCardBlock(),
        min_num=2,
        max_num=8,
        help_text="Add between 2 and 8 category cards.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Category showcase"
        icon = "folder-open-inverse"
        template = "pages/blocks/category_showcase_block.html"
        help_text = "Display a grid of product category cards."



# ==================================================
# Product Showcase Item Block
# ==================================================

class ProductShowcaseItemBlock(blocks.StructBlock):
    image = ImageChooserBlock(
        help_text="Product image. Prefer transparent-background product photography.",
    )

    name = blocks.CharBlock(
        max_length=150,
        help_text="Product name.",
    )

    description = blocks.TextBlock(
        required=False,
        help_text="Short product description.",
    )

    link_label = blocks.CharBlock(
        max_length=50,
        required=False,
        help_text="Optional link text.",
    )

    link_url = blocks.CharBlock(
        max_length=255,
        required=False,
        help_text="Optional product page path or URL.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Product card"
        icon = "image"
        help_text = "A manually curated product showcase card."


# ==================================================
# Product Showcase Block
# ==================================================

class ProductShowcaseBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        max_length=200,
        help_text="Heading displayed above the products.",
    )

    introduction = blocks.TextBlock(
        required=False,
        help_text="Optional introductory text.",
    )

    products = blocks.ListBlock(
        ProductShowcaseItemBlock(),
        min_num=2,
        max_num=6,
        help_text="Add between 2 and 6 products to showcase.",
    )

    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        label = "Product showcase"
        icon = "list-ul"
        template = "pages/blocks/product_showcase_block.html"
        help_text = "Display a curated selection of product cards."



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