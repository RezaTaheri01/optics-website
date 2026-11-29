from django.db import models

from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel

from pages.blocks import PageContentBlock


class HomePage(Page):
    body = StreamField(
        PageContentBlock(),
        blank=True,
        use_json_field=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]