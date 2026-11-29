from wagtail import blocks
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel


class StandardPage(Page):
    body = StreamField(
        [
            ("heading", blocks.CharBlock()),
            ("paragraph", blocks.RichTextBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]

    parent_page_types = [
        "home.HomePage",
        "pages.StandardPage",
        "pages.AboutPage",
        "pages.ServicesPage",
        "pages.ContactPage",
    ]

    subpage_types = [
        "pages.StandardPage",
    ]


class AboutPage(Page):
    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = [
        "pages.StandardPage",
    ]


class ContactPage(Page):
    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = [
        "pages.StandardPage",
    ]


class ServicesPage(Page):
    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = [
        "pages.StandardPage",
    ]