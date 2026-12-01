
# ============================================================
# IMPORTS
# ============================================================

from django.core.exceptions import ValidationError
from django.db.models.deletion import ProtectedError
from django.test import TestCase

from .models import (
    Category,
    Product,
    SpecificationDefinition,
    ProductSpecification,
)


# ============================================================
# CATEGORY MODEL TESTS
# ============================================================

class CategoryModelTests(TestCase):

    # --------------------------------------------------------
    # Helpers
    # --------------------------------------------------------

    def create_category(
        self,
        name,
        slug,
        parent=None,
    ):
        return Category.objects.create(
            name_en=name,
            slug_en=slug,
            parent=parent,
        )

    # --------------------------------------------------------
    # Main Category
    # --------------------------------------------------------

    def test_main_category_has_no_parent(self):
        category = self.create_category(
            "Light",
            "light",
        )

        self.assertIsNone(category.parent)
        self.assertTrue(category.is_main_category)
        self.assertFalse(category.is_subcategory)

    # --------------------------------------------------------
    # Subcategory
    # --------------------------------------------------------

    def test_subcategory_can_have_main_category_as_parent(self):
        main_category = self.create_category(
            "Light",
            "light",
        )

        subcategory = self.create_category(
            "Lasers",
            "lasers",
            parent=main_category,
        )

        self.assertEqual(subcategory.parent, main_category)
        self.assertTrue(subcategory.is_subcategory)
        self.assertFalse(subcategory.is_main_category)

    # --------------------------------------------------------
    # Hierarchy Validation
    # --------------------------------------------------------

    def test_subcategory_cannot_be_parent(self):
        main_category = self.create_category(
            "Light",
            "light",
        )

        subcategory = self.create_category(
            "Lasers",
            "lasers",
            parent=main_category,
        )

        third_level = Category(
            name_en="Laser Diodes",
            slug_en="laser-diodes",
            parent=subcategory,
        )

        with self.assertRaises(ValidationError):
            third_level.clean()

    def test_category_cannot_be_its_own_parent(self):
        category = self.create_category(
            "Light",
            "light",
        )

        category.parent = category  # pyright: ignore[reportAttributeAccessIssue]

        with self.assertRaises(ValidationError):
            category.clean()

    def test_main_category_with_children_cannot_become_subcategory(self):
        main_category = self.create_category(
            "Light",
            "light",
        )

        self.create_category(
            "Lasers",
            "lasers",
            parent=main_category,
        )

        another_main_category = self.create_category(
            "Optics",
            "optics",
        )

        main_category.parent = another_main_category  # pyright: ignore[reportAttributeAccessIssue]

        with self.assertRaises(ValidationError):
            main_category.clean()

    # --------------------------------------------------------
    # Breadcrumbs
    # --------------------------------------------------------

    def test_main_category_breadcrumbs(self):
        main_category = self.create_category(
            "Light",
            "light",
        )

        self.assertEqual(
            main_category.get_breadcrumbs(),
            [main_category],
        )

    def test_subcategory_breadcrumbs(self):
        main_category = self.create_category(
            "Light",
            "light",
        )

        subcategory = self.create_category(
            "Lasers",
            "lasers",
            parent=main_category,
        )

        self.assertEqual(
            subcategory.get_breadcrumbs(),
            [main_category, subcategory],
        )

    # --------------------------------------------------------
    # Deletion Protection
    # --------------------------------------------------------

    def test_main_category_cannot_be_deleted_while_children_exist(self):
        main_category = self.create_category(
            "Light",
            "light",
        )

        self.create_category(
            "Lasers",
            "lasers",
            parent=main_category,
        )

        with self.assertRaises(ProtectedError):
            main_category.delete()


# ============================================================
# PRODUCT NAVIGATION CONTEXT PROCESSOR TESTS
# ============================================================

class ProductNavigationContextProcessorTests(TestCase):

    # --------------------------------------------------------
    # Setup
    # --------------------------------------------------------

    def setUp(self):
        self.main_category = Category.objects.create(
            name_en="Light",
            slug_en="light",
            name_fa="نور",
            slug_fa="noor",
            active=True,
        )

        self.subcategory = Category.objects.create(
            name_en="Lasers",
            slug_en="lasers",
            name_fa="لیزرها",
            slug_fa="laser-ha",
            parent=self.main_category,
            active=True,
        )

    # --------------------------------------------------------
    # English Navigation
    # --------------------------------------------------------

    def test_product_navigation_uses_english_names_and_urls(self):
        from django.test import RequestFactory
        from django.utils.translation import override

        from .context_processors import product_navigation

        request = RequestFactory().get("/en/")
        request.LANGUAGE_CODE = "en"  # pyright: ignore[reportAttributeAccessIssue]

        with override("en"):
            context = product_navigation(request)

        self.assertEqual(
            context["header_categories"][0]["name"],
            "Light",
        )

        self.assertEqual(
            context["header_categories"][0]["url"],
            "/en/catalog/light/",
        )

        self.assertEqual(
            context["header_categories"][0]["subcategories"][0]["url"],
            "/en/catalog/light/lasers/",
        )

    # --------------------------------------------------------
    # Persian Navigation
    # --------------------------------------------------------

    def test_product_navigation_uses_persian_names_and_urls(self):
        from django.test import RequestFactory
        from django.utils.translation import override

        from .context_processors import product_navigation

        request = RequestFactory().get("/fa/")
        request.LANGUAGE_CODE = "fa"  # pyright: ignore[reportAttributeAccessIssue]

        with override("fa"):
            context = product_navigation(request)

        self.assertEqual(
            context["header_categories"][0]["name"],
            "نور",
        )

        self.assertEqual(
            context["header_categories"][0]["url"],
            "/fa/catalog/noor/",
        )

        self.assertEqual(
            context["header_categories"][0]["subcategories"][0]["url"],
            "/fa/catalog/noor/laser-ha/",
        )


# ============================================================
# PRODUCT SPECIFICATION VALIDATION TESTS
# ============================================================

class ProductSpecificationValidationTests(TestCase):

    # --------------------------------------------------------
    # Setup
    # --------------------------------------------------------

    def setUp(self):
        self.category = Category.objects.create(
            name_en="Light",
            slug_en="light",
        )

        self.product = Product.objects.create(
            sku="TEST-001",
            category=self.category,
            name_en="Test Product",
            slug_en="test-product",
        )

    # --------------------------------------------------------
    # Helpers
    # --------------------------------------------------------

    def create_definition(
        self,
        name,
        value_type,
    ):
        # Make each definition slug unique.
        slug = (
            f"{name.lower().replace(' ', '-')}"
            f"-{SpecificationDefinition.objects.count()}"
        )

        return SpecificationDefinition.objects.create(
            name=name,
            slug=slug,
            value_type=value_type,
        )

    def validate_value(
        self,
        value_type,
        value,
    ):
        definition = self.create_definition(
            f"Test {value_type}",
            value_type,
        )

        specification = ProductSpecification(
            product=self.product,
            definition=definition,
            value=value,
        )

        # Run model validation directly.
        specification.clean()

    # --------------------------------------------------------
    # Integer Validation
    # --------------------------------------------------------

    def test_integer_accepts_valid_value(self):
        self.validate_value(
            "integer",
            "1064",
        )

    def test_integer_rejects_text(self):
        with self.assertRaises(ValidationError):
            self.validate_value(
                "integer",
                "abc",
            )

    def test_integer_rejects_decimal(self):
        with self.assertRaises(ValidationError):
            self.validate_value(
                "integer",
                "1064.5",
            )

    def test_integer_accepts_negative_value(self):
        self.validate_value(
            "integer",
            "-1064",
        )

    # --------------------------------------------------------
    # Decimal Validation
    # --------------------------------------------------------

    def test_decimal_accepts_valid_value(self):
        self.validate_value(
            "decimal",
            "1064.5",
        )

    def test_decimal_rejects_text(self):
        with self.assertRaises(ValidationError):
            self.validate_value(
                "decimal",
                "abc",
            )

    def test_decimal_rejects_infinity(self):
        with self.assertRaises(ValidationError):
            self.validate_value(
                "decimal",
                "Infinity",
            )

    # --------------------------------------------------------
    # Boolean Validation
    # --------------------------------------------------------

    def test_boolean_accepts_true(self):
        self.validate_value(
            "boolean",
            "True",
        )

    def test_boolean_accepts_false(self):
        self.validate_value(
            "boolean",
            "False",
        )

    def test_boolean_accepts_lowercase_values(self):
        self.validate_value(
            "boolean",
            "true",
        )

        self.validate_value(
            "boolean",
            "false",
        )

    def test_boolean_rejects_invalid_value(self):
        with self.assertRaises(ValidationError):
            self.validate_value(
                "boolean",
                "yes",
            )

    # --------------------------------------------------------
    # Text Validation
    # --------------------------------------------------------

    def test_text_accepts_text(self):
        self.validate_value(
            "text",
            "Nd:YAG",
        )

    # --------------------------------------------------------
    # Empty Value Validation
    # --------------------------------------------------------

    def test_empty_value_is_allowed(self):
        self.validate_value(
            "integer",
            "",
        )
 

class CatalogViewTests(TestCase):
    def setUp(self):
        from django.test import Client
        from wagtail.models import Page, Site

        root = Page.get_first_root_node()
        Site.objects.update_or_create(
            hostname="testserver",
            defaults={"root_page": root, "is_default_site": True},
        )
        self.client = Client()

        self.main_category = Category.objects.create(
            name_en="Optics",
            name_fa="اپتیک",
            slug_en="optics",
            slug_fa="aptek",
            active=True,
        )
        self.subcategory = Category.objects.create(
            name_en="Mirrors",
            name_fa="آینه‌ها",
            slug_en="mirrors",
            slug_fa="ayeneha",
            parent=self.main_category,
            active=True,
        )
        self.product = Product.objects.create(
            sku="MIR-001",
            category=self.subcategory,
            name_en="Laser Mirror",
            name_fa="آینه لیزری",
            slug_en="laser-mirror",
            slug_fa="ayene-lizari",
            short_description_en="A precision mirror.",
            short_description_fa="یک آینه دقیق.",
            active=True,
        )

    def test_catalog_index_has_language_metadata(self):
        response = self.client.get("/en/catalog/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'rel="canonical"')
        self.assertContains(response, 'hreflang="fa"')
        self.assertContains(response, "Optics", html=False)

    def test_persian_product_page_uses_persian_content(self):
        response = self.client.get(
            "/fa/catalog/aptek/ayeneha/ayene-lizari/"
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "آینه لیزری", html=False)
        self.assertContains(response, "SKU", html=False)

    def test_product_page_uses_fallback_when_persian_slug_is_missing(self):
        self.product.slug_fa = ""
        self.product.save(update_fields=["slug_fa"])
        response = self.client.get(
            "/fa/catalog/aptek/ayeneha/laser-mirror/"
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "آینه لیزری", html=False)

    def test_sitemap_and_robots_are_available(self):
        sitemap = self.client.get("/sitemap.xml")
        robots = self.client.get("/robots.txt")
        self.assertEqual(sitemap.status_code, 200)
        self.assertContains(sitemap, "/en/catalog/", html=False)
        self.assertEqual(robots.status_code, 200)
        self.assertContains(robots, "Sitemap:", html=False)
