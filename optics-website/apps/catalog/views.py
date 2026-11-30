from django.db.models import Prefetch
from django.http import Http404
from django.shortcuts import render

from .models import Category, Product, ProductImage


# ============================================================
# LANGUAGE / URL HELPERS
# ============================================================

def get_language_switch_urls(en_url, fa_url):
    return {
        "en": en_url,
        "fa": fa_url,
    }


def localized(value_en, value_fa, language_code):
    if language_code == "fa" and value_fa:
        return value_fa
    return value_en or value_fa


def absolute_path(request, path):
    return request.build_absolute_uri(path)


def seo_context(request, title, description="", image=None):
    seo_image = ""

    if image:
        seo_image = image.get_rendition("original").url

    return {
        "seo_title": title,
        "seo_description": description,
        "seo_image": seo_image,
        "canonical_url": request.build_absolute_uri(),
    }


# ============================================================
# CATEGORY HELPERS
# ============================================================

def get_category_by_slug(slug, language_code, **filters):
    slug_field = "slug_fa" if language_code == "fa" else "slug_en"

    category = Category.objects.filter(
        **filters,
        **{slug_field: slug},
    ).first()

    if category is None and language_code == "fa":
        category = Category.objects.filter(
            **filters,
            slug_en=slug,
        ).first()

    if category is None:
        raise Http404("Category not found.")

    return category


# ============================================================
# PRODUCT HELPERS
# ============================================================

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
            )
        )
    )


def get_product_by_slug(slug, language_code, category):
    slug_field = "slug_fa" if language_code == "fa" else "slug_en"
    product = product_queryset(category).filter(**{slug_field: slug}).first()

    if product is None:
        fallback_field = "slug_en" if language_code == "fa" else "slug_fa"
        product = product_queryset(category).filter(**{fallback_field: slug}).first()

    if product is None:
        raise Http404("Product not found.")

    return product


# ============================================================
# CATALOG INDEX
# ============================================================

def catalog_index(request):
    main_categories = (
        Category.objects
        .filter(active=True, parent__isnull=True)
        .prefetch_related(
            Prefetch(
                "children",
                queryset=Category.objects.filter(active=True),
            )
        )
    )

    context = {
        "main_categories": main_categories,
        "language_switch_urls": get_language_switch_urls(
            "/en/catalog/",
            "/fa/catalog/",
        ),
        **seo_context(
            request,
            "Product Catalog" if request.LANGUAGE_CODE != "fa" else "کاتالوگ محصولات",
            "Explore our optical and photonics products by category."
            if request.LANGUAGE_CODE != "fa"
            else "محصولات اپتیک و فوتونیک ما را بر اساس دسته‌بندی بررسی کنید.",
        ),
    }
    return render(request, "catalog/catalog_index.html", context)


# ============================================================
# MAIN CATEGORY DETAIL
# ============================================================

def main_category_detail(request, main_slug):
    main_category = get_category_by_slug(
        main_slug,
        request.LANGUAGE_CODE,
        parent__isnull=True,
        active=True,
    )
    subcategories = Category.objects.filter(parent=main_category, active=True)

    title = localized(main_category.seo_title_en, main_category.seo_title_fa, request.LANGUAGE_CODE)
    title = title or localized(main_category.name_en, main_category.name_fa, request.LANGUAGE_CODE)
    description = localized(main_category.seo_description_en, main_category.seo_description_fa, request.LANGUAGE_CODE)
    description = description or localized(main_category.description_en, main_category.description_fa, request.LANGUAGE_CODE)

    context = {
        "main_category": main_category,
        "subcategories": subcategories,
        "breadcrumbs": [main_category],
        "language_switch_urls": get_language_switch_urls(
            f"/en/catalog/{main_category.slug_en}/",
            f"/fa/catalog/{main_category.slug_fa or main_category.slug_en}/",
        ),
        **seo_context(request, title, description, main_category.image),
    }
    return render(request, "catalog/main_category_detail.html", context)


# ============================================================
# SUBCATEGORY DETAIL
# ============================================================

def subcategory_detail(request, main_slug, sub_slug):
    main_category = get_category_by_slug(
        main_slug, request.LANGUAGE_CODE, parent__isnull=True, active=True
    )
    subcategory = get_category_by_slug(
        sub_slug, request.LANGUAGE_CODE, parent=main_category, active=True
    )
    products = (
        Product.objects
        .filter(category=subcategory, active=True)
        .select_related("primary_image", "category")
        .order_by("sort_order", "name_en")
    )

    title = localized(subcategory.seo_title_en, subcategory.seo_title_fa, request.LANGUAGE_CODE)
    title = title or localized(subcategory.name_en, subcategory.name_fa, request.LANGUAGE_CODE)
    description = localized(subcategory.seo_description_en, subcategory.seo_description_fa, request.LANGUAGE_CODE)
    description = description or localized(subcategory.description_en, subcategory.description_fa, request.LANGUAGE_CODE)

    context = {
        "main_category": main_category,
        "subcategory": subcategory,
        "products": products,
        "breadcrumbs": [main_category, subcategory],
        "language_switch_urls": get_language_switch_urls(
            f"/en/catalog/{main_category.slug_en}/{subcategory.slug_en}/",
            f"/fa/catalog/{main_category.slug_fa or main_category.slug_en}/{subcategory.slug_fa or subcategory.slug_en}/",
        ),
        **seo_context(request, title, description, subcategory.image),
    }
    return render(request, "catalog/subcategory_detail.html", context)


# ============================================================
# PRODUCT DETAIL
# ============================================================

def product_detail(request, main_slug, sub_slug, product_slug):
    main_category = get_category_by_slug(
        main_slug, request.LANGUAGE_CODE, parent__isnull=True, active=True
    )
    subcategory = get_category_by_slug(
        sub_slug, request.LANGUAGE_CODE, parent=main_category, active=True
    )
    product = get_product_by_slug(product_slug, request.LANGUAGE_CODE, subcategory)

    product_name = localized(product.name_en, product.name_fa, request.LANGUAGE_CODE)
    seo_title = localized(product.seo_title_en, product.seo_title_fa, request.LANGUAGE_CODE) or product_name
    seo_description = localized(
        product.seo_description_en,
        product.seo_description_fa,
        request.LANGUAGE_CODE,
    ) or localized(
        product.short_description_en,
        product.short_description_fa,
        request.LANGUAGE_CODE,
    )

    context = {
        "main_category": main_category,
        "subcategory": subcategory,
        "product": product,
        "additional_images": product.images.all(), # pyright: ignore[reportAttributeAccessIssue]
        "breadcrumbs": [main_category, subcategory, product],
        "language_switch_urls": get_language_switch_urls(
            f"/en/catalog/{main_category.slug_en}/{subcategory.slug_en}/{product.slug_en}/",
            f"/fa/catalog/{main_category.slug_fa or main_category.slug_en}/{subcategory.slug_fa or subcategory.slug_en}/{product.slug_fa or product.slug_en}/",
        ),
        **seo_context(request, seo_title, seo_description, product.primary_image),
    }
    return render(request, "catalog/product_detail.html", context)
