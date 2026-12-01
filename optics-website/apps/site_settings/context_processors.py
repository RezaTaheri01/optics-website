from __future__ import annotations

import json

from django.urls import reverse
from django.utils.safestring import mark_safe


def _localized(en_value, fa_value, language_code: str):
    if language_code == "fa":
        return fa_value or en_value
    return en_value or fa_value


def site_navigation(request):
    """Expose already-localized site settings so templates stay presentation-only."""
    language_code = getattr(request, "LANGUAGE_CODE", "en")
    settings = getattr(request, "_site_settings", None)

    if settings is None:
        from .models import SiteSettings

        try:
            settings = SiteSettings.for_request(request)
        except Exception:
            settings = None

    if not settings:
        return {
            "localized_site": {},
            "navigation_items": [],
            "footer_links": [],
            "social_links": [],
        }

    navigation_items = []
    for item in settings.main_navigation or []:
        value = item.value
        if not value.get("enabled"):
            continue
        if (value.get("label_en") or "").strip().lower() == "products" or value.get("label_fa") == "محصولات":
            continue
        page = value.get("page")
        url = value.get("url")
        if not page and not url:
            continue
        navigation_items.append(
            {
                "label": _localized(value.get("label_en"), value.get("label_fa"), language_code),
                "url": page.localized.url if page else url,
                "is_internal": bool(page),
            }
        )

    footer_links = []
    for item in settings.footer_links or []:
        value = item.value
        if not value.get("enabled"):
            continue
        page = value.get("page")
        url = value.get("url")
        route = value.get("route")
        destination = None
        if page:
            destination = page.localized.url
        elif route:
            try:
                destination = reverse(route)
            except Exception:
                destination = None
        elif url:
            destination = url
        if destination:
            footer_links.append(
                {
                    "label": _localized(value.get("label_en"), value.get("label_fa"), language_code),
                    "url": destination,
                }
            )

    social_links = []
    for item in settings.social_links or []:
        value = item.value
        if not value.get("url"):
            continue
        social_links.append(
            {
                "label": _localized(
                    value.get("label_en"),
                    value.get("label_fa"),
                    language_code,
                ) or value.get("icon_name"),
                "url": value.get("url"),
                "icon": value.get("custom_icon"),
            }
        )

    localized_site = {
        "company_name": _localized(
            settings.company_name_en,
            settings.company_name_fa,
            language_code,
        ) or _localized(settings.legal_name_en, settings.legal_name_fa, language_code),
        "company_description": _localized(
            settings.company_description_en,
            settings.company_description_fa,
            language_code,
        ),
        "footer_description": _localized(
            settings.footer_description_en,
            settings.footer_description_fa,
            language_code,
        ),
        "mobile_phone": settings.mobile_phone,
        "telephone": settings.telephone,
        "email": settings.email,
        "quotation_email": settings.quotation_email,
        "address": _localized(settings.address_en, settings.address_fa, language_code),
        "working_hours": _localized(
            settings.working_hours_en,
            settings.working_hours_fa,
            language_code,
        ),
        "copyright": _localized(settings.copyright_en, settings.copyright_fa, language_code),
    }

    base_url = request.build_absolute_uri("/").rstrip("/")
    logo_url = None
    if settings.logo:
        try:
            logo_url = request.build_absolute_uri(settings.logo.get_rendition("width-600").url)
        except Exception:
            logo_url = request.build_absolute_uri(settings.logo.file.url)

    organization_schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": localized_site["company_name"] or "Optics Company",
        "url": base_url,
    }
    if logo_url:
        organization_schema["logo"] = logo_url

    website_schema = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": localized_site["company_name"] or "Optics Company",
        "url": base_url,
    }

    def safe_json(value):
        return mark_safe(
            json.dumps(value, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e")
        )

    return {
        "html_dir": "rtl" if language_code == "fa" else "ltr",
        "home_url": f"/{language_code}/",
        "localized_site": localized_site,
        "organization_schema": safe_json(organization_schema),
        "website_schema": safe_json(website_schema),
        "navigation_items": navigation_items,
        "footer_links": footer_links,
        "social_links": social_links,
    }
