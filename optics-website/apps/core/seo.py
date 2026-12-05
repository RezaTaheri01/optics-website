"""SEO helpers shared by views and context processors."""

import json
import logging

from django.utils.safestring import mark_safe

logger = logging.getLogger(__name__)


def safe_json(value):
    """Serialize JSON-LD so it can be embedded safely inside a <script> element."""
    return mark_safe(
        json.dumps(value, ensure_ascii=False)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )


def image_url(image, spec="width-1200"):
    """Rendition URL with a safe fallback to the original file (``""`` if unavailable)."""
    if not image:
        return ""
    try:
        return image.get_rendition(spec).url
    except Exception:
        logger.warning("Could not generate Wagtail image rendition; trying original file URL", exc_info=True)
        try:
            return image.file.url
        except Exception:
            logger.warning("Could not resolve original Wagtail image URL", exc_info=True)
            return ""


def seo_context(request, title, description="", image=None, robots="index, follow"):
    """Template context consumed by ``templates/includes/seo_meta.html``."""
    return {
        "seo_title": title,
        "seo_description": description,
        # Absolute so og:image/twitter:image work with local and remote storage alike.
        "seo_image_url": request.build_absolute_uri(image_url(image)) if image else "",
        "canonical_url": request.build_absolute_uri(request.path),
        "robots": robots,
    }
