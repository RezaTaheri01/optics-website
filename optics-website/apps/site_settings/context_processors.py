import logging

from django.urls import NoReverseMatch, reverse

from apps.core.i18n import current_language, localized
from apps.core.seo import image_url, safe_json

logger = logging.getLogger(__name__)

DEFAULT_COMPANY_NAME = "Optics Company"


def _page_url(page):
    """Localized URL of a chosen page, or ``None`` if it is not routable."""
    try:
        return page.localized.url
    except Exception:
        logger.exception("Could not resolve localized URL for page %s", getattr(page, "pk", None))
        return None


def _navigation_items(settings, language_code):
    items = []
    for item in settings.main_navigation or []:
        value = item.value
        if not value.get("enabled"):
            continue
        # The Products entry is generated from the catalog (header mega-menu),
        # so an editor-defined "Products" item would be a duplicate.
        if (value.get("label_en") or "").strip().lower() == "products" or (
            (value.get("label_fa") or "").strip() == "محصولات"
        ):
            continue
        page = value.get("page")
        url = _page_url(page) if page else value.get("url")
        if not url:
            continue
        items.append(
            {
                "label": localized(value.get("label_en"), value.get("label_fa"), language_code),
                "url": url,
                "is_internal": bool(page),
            }
        )
    return items


def _footer_links(settings, language_code):
    links = []
    for item in settings.footer_links or []:
        value = item.value
        if not value.get("enabled"):
            continue
        destination = None
        if value.get("page"):
            destination = _page_url(value["page"])
        elif value.get("route"):
            try:
                destination = reverse(value["route"])
            except NoReverseMatch:
                destination = None
        elif value.get("url"):
            destination = value["url"]
        if destination:
            links.append(
                {
                    "label": localized(value.get("label_en"), value.get("label_fa"), language_code),
                    "url": destination,
                }
            )
    return links


def _social_links(settings, language_code):
    links = []
    for item in settings.social_links or []:
        value = item.value
        if not value.get("url"):
            continue
        links.append(
            {
                "label": localized(value.get("label_en"), value.get("label_fa"), language_code)
                or value.get("icon_name"),
                "url": value.get("url"),
                "icon": value.get("custom_icon"),
                "icon_name": (value.get("icon_name") or "").strip().lower(),
            }
        )
    return links


def site_navigation(request):
    """Expose already-localized site settings so templates stay presentation-only."""
    language_code = current_language(request)
    base_context = {
        "html_dir": "rtl" if language_code == "fa" else "ltr",
        "home_url": f"/{language_code}/",
        "current_language": language_code,
        "localized_site": {},
        "navigation_items": [],
        "footer_links": [],
        "social_links": [],
    }

    settings = getattr(request, "_site_settings", None)
    if settings is None:
        from .models import SiteSettings

        try:
            settings = SiteSettings.for_request(request)
        except Exception:
            logger.exception("Could not load site settings for request %s", request.path)
            settings = None

    if not settings:
        return base_context

    def pick(field):
        return localized(
            getattr(settings, f"{field}_en"), getattr(settings, f"{field}_fa"), language_code
        )

    localized_site = {
        "company_name": pick("company_name") or pick("legal_name"),
        "legal_name": pick("legal_name"),
        "company_description": pick("company_description"),
        "footer_description": pick("footer_description"),
        "seo_title": pick("seo_title"),
        "seo_description": pick("seo_description"),
        "mobile_phone": settings.mobile_phone,
        "telephone": settings.telephone,
        "email": settings.email,
        "quotation_email": settings.quotation_email or settings.email,
        "address": pick("address"),
        "working_hours": pick("working_hours"),
        "copyright": pick("copyright"),
        "map_url": (
            "https://www.google.com/maps/search/?api=1&query="
            f"{settings.latitude},{settings.longitude}"
            if settings.latitude is not None and settings.longitude is not None
            else ""
        ),
    }

    base_url = request.build_absolute_uri("/").rstrip("/")
    company_name = localized_site["company_name"] or DEFAULT_COMPANY_NAME

    organization_schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": company_name,
        "url": base_url,
    }
    if settings.logo:
        organization_schema["logo"] = request.build_absolute_uri(
            image_url(settings.logo, "width-600")
        )
    if settings.email:
        organization_schema["email"] = settings.email
    if settings.telephone or settings.mobile_phone:
        organization_schema["telephone"] = settings.telephone or settings.mobile_phone

    website_schema = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": company_name,
        "url": base_url,
    }

    return {
        **base_context,
        "localized_site": localized_site,
        "organization_schema": safe_json(organization_schema),
        "website_schema": safe_json(website_schema),
        "navigation_items": _navigation_items(settings, language_code),
        "footer_links": _footer_links(settings, language_code),
        "social_links": _social_links(settings, language_code),
    }
