"""Public catalog views: index → main category → subcategory → product."""

from django.core.paginator import Paginator
from django.db.models import Count, Prefetch, Q
from django.http import Http404
from django.shortcuts import render
from django.utils.translation import gettext

from apps.core.i18n import current_language, language_codes, localized_reverse
from apps.core.seo import image_url, safe_json, seo_context

from .models import Category, Product, ProductImage, ProductSpecification

PRODUCTS_PER_PAGE = 12
RELATED_PRODUCTS_LIMIT = 4


# ============================================================
# Helpers
# ============================================================

def active_products():
    return Product.objects.filter(active=True).select_related("primary_image", "category__parent")


def get_category_by_slug(slug, language_code, **filters):
    """Find a category by the slug of the requested language, then the other language."""
    queryset = Category.objects.filter(**filters).select_related("image", "parent")
    primary, fallback = ("slug_fa", "slug_en") if language_code == "fa" else ("slug_en", "slug_fa")

    category = queryset.filter(**{primary: slug}).first()
    if category is None:
        category = queryset.exclude(**{fallback: ""}).filter(**{fallback: slug}).first()
    if category is None:
        raise Http404("Category not found.")
    return category


def get_product_by_slug(slug, language_code, category):
    queryset = (
        Product.objects.filter(category=category, active=True)
        .select_related("category__parent", "primary_image")
        .prefetch_related(
            Prefetch(
                "images",
                queryset=ProductImage.objects.select_related("image").order_by("sort_order", "id"),
            ),
            Prefetch(
                "specifications",
                queryset=ProductSpecification.objects.select_related("definition"),
            ),
        )
    )
    primary, fallback = ("slug_fa", "slug_en") if language_code == "fa" else ("slug_en", "slug_fa")

    product = queryset.filter(**{primary: slug}).first()
    if product is None:
        product = queryset.exclude(**{fallback: ""}).filter(**{fallback: slug}).first()
    if product is None:
        raise Http404("Product not found.")
    return product


def category_card(category, language_code):
    return {
        "object": category,
        "name": category.get_name(language_code),
        "description": category.get_description(language_code),
        "url": category.get_url(language_code),
        "image_alt": category.get_name(language_code),
        "product_count": getattr(category, "product_count", None),
    }


def product_card(product, language_code):
    return {
        "object": product,
        "name": product.get_name(language_code),
        "description": product.get_short_description(language_code),
        "url": product.get_url(language_code),
    }


def breadcrumbs(language_code, *trail):
    """``[{name, url}]`` starting at the catalog index; ``trail`` = (name, url) pairs."""
    crumbs = [
        {
            "name": gettext("Product catalog"),
            "url": localized_reverse("catalog:index", language_code),
        }
    ]
    crumbs.extend({"name": name, "url": url} for name, url in trail)
    return crumbs


def resolve_hierarchy(request, main_slug, sub_slug=None):
    language_code = current_language(request)
    main_category = get_category_by_slug(
        main_slug, language_code, parent__isnull=True, active=True
    )
    subcategory = None
    if sub_slug is not None:
        subcategory = get_category_by_slug(
            sub_slug, language_code, parent=main_category, active=True
        )
    return language_code, main_category, subcategory


# ============================================================
# Views
# ============================================================

def catalog_index(request):
    language_code = current_language(request)
    main_categories = (
        Category.objects.filter(active=True, parent__isnull=True)
        .select_related("image")
        .order_by("sort_order", "name_en")
        .prefetch_related(
            Prefetch(
                "children",
                queryset=Category.objects.filter(active=True)
                .select_related("image", "parent")
                .order_by("sort_order", "name_en"),
            )
        )
    )

    categories = []
    for category in main_categories:
        card = category_card(category, language_code)
        card["subcategories"] = [
            {"name": child.get_name(language_code), "url": child.get_url(language_code)}
            for child in category.children.all()
        ]
        card["count"] = len(card["subcategories"])
        categories.append(card)

    return render(
        request,
        "catalog/catalog_index.html",
        {
            "main_categories": categories,
            "breadcrumbs": breadcrumbs(language_code),
            "language_switch_urls": {
                code: localized_reverse("catalog:index", code) for code in language_codes()
            },
            **seo_context(
                request,
                gettext("Product Catalog"),
                gettext("Explore our optical and photonics products by category."),
            ),
        },
    )


def main_category_detail(request, main_slug):
    language_code, main_category, _ = resolve_hierarchy(request, main_slug)

    subcategories = (
        Category.objects.filter(parent=main_category, active=True)
        .select_related("image", "parent")
        .annotate(product_count=Count("products", filter=Q(products__active=True)))
        .order_by("sort_order", "name_en")
    )

    return render(
        request,
        "catalog/main_category_detail.html",
        {
            "main_category": main_category,
            "main_category_name": main_category.get_name(language_code),
            "main_category_description": main_category.get_description(language_code),
            "subcategories": [category_card(c, language_code) for c in subcategories],
            "breadcrumbs": breadcrumbs(
                language_code,
                (main_category.get_name(language_code), main_category.get_url(language_code)),
            ),
            "language_switch_urls": main_category.get_language_urls(),
            **seo_context(
                request,
                main_category.get_seo_title(language_code),
                main_category.get_seo_description(language_code),
                main_category.image,
            ),
        },
    )


def subcategory_detail(request, main_slug, sub_slug):
    language_code, main_category, subcategory = resolve_hierarchy(request, main_slug, sub_slug)

    products = active_products().filter(category=subcategory).order_by("sort_order", "name_en")
    page_obj = Paginator(products, PRODUCTS_PER_PAGE).get_page(request.GET.get("page"))

    sibling_categories = (
        Category.objects.filter(parent=main_category, active=True)
        .select_related("parent")
        .order_by("sort_order", "name_en")
    )

    return render(
        request,
        "catalog/subcategory_detail.html",
        {
            "main_category": main_category,
            "main_category_name": main_category.get_name(language_code),
            "main_category_url": main_category.get_url(language_code),
            "subcategory": subcategory,
            "subcategory_name": subcategory.get_name(language_code),
            "subcategory_description": subcategory.get_description(language_code),
            "sibling_categories": [
                {
                    "name": sibling.get_name(language_code),
                    "url": sibling.get_url(language_code),
                    "is_current": sibling.pk == subcategory.pk,
                }
                for sibling in sibling_categories
            ],
            "products": [product_card(p, language_code) for p in page_obj.object_list],
            "breadcrumbs": breadcrumbs(
                language_code,
                (main_category.get_name(language_code), main_category.get_url(language_code)),
                (subcategory.get_name(language_code), subcategory.get_url(language_code)),
            ),
            "page_obj": page_obj,
            "is_paginated": page_obj.has_other_pages(),
            "language_switch_urls": subcategory.get_language_urls(),
            **seo_context(
                request,
                subcategory.get_seo_title(language_code),
                subcategory.get_seo_description(language_code),
                subcategory.image,
                # Paginated listing pages beyond the first should not compete in search.
                robots="noindex, follow" if page_obj.number > 1 else "index, follow",
            ),
        },
    )


def product_detail(request, main_slug, sub_slug, product_slug):
    language_code, main_category, subcategory = resolve_hierarchy(request, main_slug, sub_slug)
    product = get_product_by_slug(product_slug, language_code, subcategory)

    product_name = product.get_name(language_code)
    seo_description = product.get_seo_description(language_code)

    specifications = []
    for specification in product.specifications.all():
        definition = specification.definition
        value = (specification.value or "").strip()
        if not value:
            continue
        is_boolean = definition.value_type == definition.ValueType.BOOLEAN
        specifications.append(
            {
                "name": definition.get_name(language_code),
                "value": value,
                "unit": definition.unit,
                "boolean_value": (value.lower() == "true") if is_boolean else None,
            }
        )

    additional_images = [
        {"object": item, "image": item.image, "caption": item.get_caption(language_code)}
        for item in product.images.all()
    ]

    related_products = [
        product_card(related, language_code)
        for related in active_products()
        .filter(category=subcategory)
        .exclude(pk=product.pk)
        .order_by("sort_order", "name_en")[:RELATED_PRODUCTS_LIMIT]
    ]

    product_schema = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": product_name,
        "sku": product.sku,
        "url": request.build_absolute_uri(request.path),
        "category": subcategory.get_name(language_code),
    }
    if seo_description:
        product_schema["description"] = seo_description
    if product.primary_image:
        product_schema["image"] = [request.build_absolute_uri(image_url(product.primary_image))]

    breadcrumb_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": position,
                "name": name,
                "item": request.build_absolute_uri(url),
            }
            for position, (name, url) in enumerate(
                [
                    (gettext("Product catalog"), localized_reverse("catalog:index", language_code)),
                    (main_category.get_name(language_code), main_category.get_url(language_code)),
                    (subcategory.get_name(language_code), subcategory.get_url(language_code)),
                    (product_name, request.path),
                ],
                start=1,
            )
        ],
    }

    return render(
        request,
        "catalog/product_detail.html",
        {
            "main_category": main_category,
            "main_category_name": main_category.get_name(language_code),
            "main_category_url": main_category.get_url(language_code),
            "subcategory": subcategory,
            "subcategory_name": subcategory.get_name(language_code),
            "subcategory_url": subcategory.get_url(language_code),
            "product": product,
            "product_name": product_name,
            "product_short_description": product.get_short_description(language_code),
            "product_description": product.get_description(language_code),
            "additional_images": additional_images,
            "specifications": specifications,
            "related_products": related_products,
            "breadcrumbs": breadcrumbs(
                language_code,
                (main_category.get_name(language_code), main_category.get_url(language_code)),
                (subcategory.get_name(language_code), subcategory.get_url(language_code)),
                (product_name, request.path),
            ),
            "og_type": "product",
            "product_schema": safe_json(product_schema),
            "breadcrumb_schema": safe_json(breadcrumb_schema),
            "language_switch_urls": product.get_language_urls(),
            **seo_context(
                request,
                product.get_seo_title(language_code),
                seo_description,
                product.primary_image,
            ),
        },
    )
