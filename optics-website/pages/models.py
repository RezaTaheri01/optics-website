from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel

from pages.blocks import PageContentBlock


# ==================================================
# Standard Page
# ==================================================

class StandardPage(Page):
    body = StreamField(
        PageContentBlock(),
        blank=True,
        use_json_field=True,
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


# ==================================================
# About Page
# ==================================================

class AboutPage(Page):
    # Editable content (previously these page types rendered only their title).
    body = StreamField(
        PageContentBlock(),
        blank=True,
        use_json_field=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]

    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = [
        "pages.StandardPage",
    ]


# ==================================================
# Contact Page
# ==================================================

class ContactPage(Page):
    # Editable content (previously these page types rendered only their title).
    body = StreamField(
        PageContentBlock(),
        blank=True,
        use_json_field=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]

    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = [
        "pages.StandardPage",
    ]


# ==================================================
# Services Page
# ==================================================

class ServicesPage(Page):
    # Editable content (previously these page types rendered only their title).
    body = StreamField(
        PageContentBlock(),
        blank=True,
        use_json_field=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]

    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = [
        "pages.StandardPage",
    ]
