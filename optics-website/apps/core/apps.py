from django.apps import AppConfig


class CoreConfig(AppConfig):
    """Project-wide helpers: bilingual field resolution and shared template tags."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
    label = "core"
