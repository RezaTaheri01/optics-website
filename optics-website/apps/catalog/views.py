from django.db.models import Prefetch
import json

from django.http import Http404
from django.shortcuts import render
from django.urls import reverse
from django.utils.safestring import mark_safe
from django.utils.translation import gettext
from django.utils.translation import override

from .models import (
    Category,
    Product,
    ProductImage,
    ProductSpecification,
)


def localized(value_en, value_fa, language_code):
    if language_code == "fa":
        return value_fa or value_en
    return value_en or value_fa


def localized_url(route_name, language_code, **kwargs):
    """Build a URL using the requested language's i18n URL prefix."""
    with override(language_code):
        return reverse(route_name, kwargs=kwargs)


def get_language_switch_urls(route_name, language_kwargs, fallback_kwargs=None):
    """Return both language URLs without hardcoding language prefixes."""
    fallback_kwargs = fallback_kwargs or language_kwargs
    return {
        "en": localized_url(route_name, "en", **language_kwargs["en"]),
        "fa": localized_url(route_name, "fa", **language_kwargs.get("fa", fallback_kwargs)),
    }


def seo_context(request, title, description="", image=None, robots="index, follow"):
    seo_image_url = ""
    if image:
        try:
            seo_image_url = image.get_rendition("width-1200").url
        except Exception:
            seo_image_url = image.url

    return {
        "seo_title": title,
        "seo_description": description,
        "seo_image_url": seo_image_url,
        "canonical_url": request.build_absolute_uri(request.path),
        "robots": robots,
    }


def get_category_by_slug(slug, language_code, **filters):
    slug_field = "slug_fa" if language_code == "fa" else "slug_en"

    category = Category.objects.filter(
        **filters,
        **{slug_field: slug},
    ).select_related("image", "parent").first()

    if category is None:
        fallback_field = "slug_en" if language_code == "fa" else "slug_fa"
        if fallback_field == "slug_fa":
            category = Category.objects.filter(
                **filters,
                slug_fa=slug,
            ).exclude(slug_fa="").select_related("image", "parent").first()
        else:
            category = Category.objects.filter(
                **filters,
                slug_en=slug,
            ).select_related("image", "parent").first()

    if category is None:
        raise Http404("Category not found.")

    return category


def product_queryset(category):
    return (
        Product.objects
        .filter(category=category, active=True)
        .select_related("category", "primary_image")
        .prefetch_related(
            Prefetch(
                "images",
                queryset=ProductImage.objects
                .select_related("image")
                .order_by("sort_order", "id"),
            ),
            Prefetch(
                "specifications",
                queryset=ProductSpecification.objects.select_related("definition"),
            ),
        )
    )


def get_product_by_slug(slug, language_code, category):
    slug_field = "slug_fa" if language_code == "fa" else "slug_en"
    product = product_queryset(category).filter(**{slug_field: slug}).first()

    if product is None:
        fallback_field = "slug_en" if language_code == "fa" else "slug_fa"
        fallback_qs = product_queryset(category)
        if fallback_field == "slug_fa":
            fallback_qs = fallback_qs.exclude(slug_fa="")
        product = fallback_qs.filter(**{fallback_field: slug}).first()

    if product is None:
        raise Http404("Product not found.")

    return product


def catalog_index(request):
    main_categories = (
        Category.objects
        .filter(active=True, parent__isnull=True)
        .select_related("image")
        .prefetch_related(
            Prefetch(
                "children",
                queryset=Category.objects.filter(active=True).select_related("image").order_by("sort_order", "name_en"),
            )
        )
    )

    language_code = request.LANGUAGE_CODE
    categories = []
    for category in main_categories:
        subcategories = [
            {
                "name": localized(child.name_en, child.name_fa, language_code),
                "url": localized_url(
                    "catalog:subcategory_detail",
                    language_code,
                    main_slug=(
                        category.slug_fa or category.slug_en
                        if language_code == "fa"
                        else category.slug_en
                    ),
                    sub_slug=(
                        child.slug_fa or child.slug_en
                        if language_code == "fa"
                        else child.slug_en
                    ),
                ),
            }
            for child in category.children.all()
        ]
        categories.append(
            {
                "object": category,
                "name": localized(category.name_en, category.name_fa, language_code),
                "description": localized(
                    category.description_en,
                    category.description_fa,
                    language_code,
                ),
                "url": localized_url(
                    "catalog:main_category_detail",
                    language_code,
                    main_slug=(
                        category.slug_fa or category.slug_en
                        if language_code == "fa"
                        else category.slug_en
                    ),
                ),
                "subcategories": subcategories,
                "count": len(subcategories),
                "image_alt": localized(category.name_en, category.name_fa, language_code),
            }
        )

    title = gettext("Product Catalog")
    description = gettext("Explore our optical and photonics products by category.")

    return render(
        request,
        "catalog/catalog_index.html",
        {
            "main_categories": categories,
            "language_switch_urls": {
                "en": localized_url("catalog:index", "en"),
                "fa": localized_url("catalog:index", "fa"),
            },
            **seo_context(request, title, description),
        },
    )


def main_category_detail(request, main_slug):
    language_code = request.LANGUAGE_CODE
    main_category = get_category_by_slug(
        main_slug,
        language_code,
        parent__isnull=True,
        active=True,
    )
    subcategories = Category.objects.filter(
        parent=main_category,
        active=True,
    ).select_related("image").order_by("sort_order", "name_en")

    title = (
        localized(main_category.seo_title_en, main_category.seo_title_fa, language_code)
        or localized(main_category.name_en, main_category.name_fa, language_code)
    )
    description = (
        localized(
            main_category.seo_description_en,
            main_category.seo_description_fa,
            language_code,
        )
        or localized(
            main_category.description_en,
            main_category.description_fa,
            language_code,
        )
    )

    prepared_subcategories = []
    for category in subcategories:
        slug = (
            category.slug_fa or category.slug_en
            if language_code == "fa"
            else category.slug_en
        )
        prepared_subcategories.append(
            {
                "object": category,
                "name": localized(category.name_en, category.name_fa, language_code),
                "description": localized(
                    category.description_en,
                    category.description_fa,
                    language_code,
                ),
                "url": localized_url(
                    "catalog:subcategory_detail",
                    language_code,
                    main_slug=(
                        main_category.slug_fa or main_category.slug_en
                        if language_code == "fa"
                        else main_category.slug_en
                    ),
                    sub_slug=slug,
                ),
                "image_alt": localized(category.name_en, category.name_fa, language_code),
            }
        )

    return render(
        request,
        "catalog/main_category_detail.html",
        {
            "main_category": main_category,
            "main_category_name": localized(
                main_category.name_en,
                main_category.name_fa,
                language_code,
            ),
            "main_category_description": localized(
                main_category.description_en,
                main_category.description_fa,
                language_code,
            ),
            "subcategories": prepared_subcategories,
            "language_switch_urls": get_language_switch_urls(
                "catalog:main_category_detail",
                {
                    "en": {"main_slug": main_category.slug_en},
                    "fa": {"main_slug": main_category.slug_fa or main_category.slug_en},
                },
            ),
            **seo_context(request, title, description, main_category.image),
        },
    )


def subcategory_detail(request, main_slug, sub_slug):
    language_code = request.LANGUAGE_CODE
    main_category = get_category_by_slug(
        main_slug,
        language_code,
        parent__isnull=True,
        active=True,
    )
    subcategory = get_category_by_slug(
        sub_slug,
        language_code,
        parent=main_category,
        active=True,
    )

    products = (
        Product.objects
        .filter(category=subcategory, active=True)
        .select_related("primary_image", "category")
        .order_by("sort_order", "name_en")
    )

    prepared_products = []
    for product in products:
        prepared_products.append(
            {
                "object": product,
                "name": localized(product.name_en, product.name_fa, language_code),
                "description": localized(
                    product.short_description_en,
                    product.short_description_fa,
                    language_code,
                ),
                "url": localized_url(
                    "catalog:product_detail",
                    language_code,
                    main_slug=(
                        main_category.slug_fa or main_category.slug_en
                        if language_code == "fa"
                        else main_category.slug_en
                    ),
                    sub_slug=(
                        subcategory.slug_fa or subcategory.slug_en
                        if language_code == "fa"
                        else subcategory.slug_en
                    ),
                    product_slug=(
                        product.slug_fa or product.slug_en
                        if language_code == "fa"
                        else product.slug_en
                    ),
                ),
            }
        )

    title = (
        localized(subcategory.seo_title_en, subcategory.seo_title_fa, language_code)
        or localized(subcategory.name_en, subcategory.name_fa, language_code)
    )
    description = (
        localized(
            subcategory.seo_description_en,
            subcategory.seo_description_fa,
            language_code,
        )
        or localized(
            subcategory.description_en,
            subcategory.description_fa,
            language_code,
        )
    )

    return render(
        request,
        "catalog/subcategory_detail.html",
        {
            "main_category": main_category,
            "main_category_name": localized(
                main_category.name_en,
                main_category.name_fa,
                language_code,
            ),
            "main_category_url": localized_url(
                "catalog:main_category_detail",
                language_code,
                main_slug=(
                    main_category.slug_fa or main_category.slug_en
                    if language_code == "fa"
                    else main_category.slug_en
                ),
            ),
            "subcategory": subcategory,
            "subcategory_name": localized(
                subcategory.name_en,
                subcategory.name_fa,
                language_code,
            ),
            "subcategory_description": localized(
                subcategory.description_en,
                subcategory.description_fa,
                language_code,
            ),
            "products": prepared_products,
            "language_switch_urls": get_language_switch_urls(
                "catalog:subcategory_detail",
                {
                    "en": {
                        "main_slug": main_category.slug_en,
                        "sub_slug": subcategory.slug_en,
                    },
                    "fa": {
                        "main_slug": main_category.slug_fa or main_category.slug_en,
                        "sub_slug": subcategory.slug_fa or subcategory.slug_en,
                    },
                },
            ),
            **seo_context(request, title, description, subcategory.image),
        },
    )


def product_detail(request, main_slug, sub_slug, product_slug):
    language_code = request.LANGUAGE_CODE
    main_category = get_category_by_slug(
        main_slug,
        language_code,
        parent__isnull=True,
        active=True,
    )
    subcategory = get_category_by_slug(
        sub_slug,
        language_code,
        parent=main_category,
        active=True,
    )
    product = get_product_by_slug(product_slug, language_code, subcategory)

    product_name = localized(product.name_en, product.name_fa, language_code)
    seo_title = (
        localized(product.seo_title_en, product.seo_title_fa, language_code)
        or product_name
    )
    seo_description = (
        localized(product.seo_description_en, product.seo_description_fa, language_code)
        or localized(
            product.short_description_en,
            product.short_description_fa,
            language_code,
        )
    )

    specifications = []
    for specification in product.specifications.all():
        definition = specification.definition
        value = (specification.value or "").strip()
        boolean_value = None
        if definition.value_type == "boolean":
            boolean_value = value.lower() == "true"

        specifications.append(
            {
                "name": localized(definition.name, definition.name_fa, language_code),
                "value": value,
                "unit": definition.unit,
                "boolean_value": boolean_value,
            }
        )

    additional_images = list(product.images.all())

    product_schema = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": product_name,
        "sku": product.sku,
        "url": request.build_absolute_uri(request.path),
    }
    if seo_description:
        product_schema["description"] = seo_description
    if product.primary_image:
        try:
            product_schema["image"] = [
                request.build_absolute_uri(product.primary_image.get_rendition("width-1200").url)
            ]
        except Exception:
            product_schema["image"] = [request.build_absolute_uri(product.primary_image.file.url)]

    return render(
        request,
        "catalog/product_detail.html",
        {
            "main_category": main_category,
            "main_category_name": localized(
                main_category.name_en,
                main_category.name_fa,
                language_code,
            ),
            "subcategory": subcategory,
            "subcategory_name": localized(
                subcategory.name_en,
                subcategory.name_fa,
                language_code,
            ),
            "main_category_url": localized_url(
                "catalog:main_category_detail",
                language_code,
                main_slug=(
                    main_category.slug_fa or main_category.slug_en
                    if language_code == "fa"
                    else main_category.slug_en
                ),
            ),
            "subcategory_url": localized_url(
                "catalog:subcategory_detail",
                language_code,
                main_slug=(
                    main_category.slug_fa or main_category.slug_en
                    if language_code == "fa"
                    else main_category.slug_en
                ),
                sub_slug=(
                    subcategory.slug_fa or subcategory.slug_en
                    if language_code == "fa"
                    else subcategory.slug_en
                ),
            ),
            "product": product,
            "product_name": product_name,
            "product_short_description": localized(
                product.short_description_en,
                product.short_description_fa,
                language_code,
            ),
            "product_description": localized(
                product.description_en,
                product.description_fa,
                language_code,
            ),
            "additional_images": additional_images,
            "specifications": specifications,
            "product_schema": mark_safe(json.dumps(product_schema, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e")),
            "language_switch_urls": get_language_switch_urls(
                "catalog:product_detail",
                {
                    "en": {
                        "main_slug": main_category.slug_en,
                        "sub_slug": subcategory.slug_en,
                        "product_slug": product.slug_en,
                    },
                    "fa": {
                        "main_slug": main_category.slug_fa or main_category.slug_en,
                        "sub_slug": subcategory.slug_fa or subcategory.slug_en,
                        "product_slug": product.slug_fa or product.slug_en,
                    },
                },
            ),
            **seo_context(
                request,
                seo_title,
                seo_description,
                product.primary_image,
            ),
        },
    )
