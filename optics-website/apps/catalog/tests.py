
from django.core.exceptions import ValidationError
from django.db.models.deletion import ProtectedError
from django.test import TestCase

from .models import Category


class CategoryModelTests(TestCase):
    # ==================================================
    # Helpers
    # ==================================================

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

    # ==================================================
    # Main Category
    # ==================================================

    def test_main_category_has_no_parent(self):
        category = self.create_category(
            "Light",
            "light",
        )

        self.assertIsNone(category.parent)
        self.assertTrue(category.is_main_category)
        self.assertFalse(category.is_subcategory)

    # ==================================================
    # Subcategory
    # ==================================================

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

    # ==================================================
    # Hierarchy Validation
    # ==================================================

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

        category.parent = category # pyright: ignore[reportAttributeAccessIssue]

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

        main_category.parent = another_main_category # pyright: ignore[reportAttributeAccessIssue]

        with self.assertRaises(ValidationError):
            main_category.clean()

    # ==================================================
    # Breadcrumbs
    # ==================================================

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

    # ==================================================
    # Deletion Protection
    # ==================================================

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


class ProductNavigationContextProcessorTests(TestCase):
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

    def test_product_navigation_uses_english_names_and_urls(self):
        from django.test import RequestFactory
        from django.utils.translation import override

        from .context_processors import product_navigation

        request = RequestFactory().get("/en/")
        request.LANGUAGE_CODE = "en" # pyright: ignore[reportAttributeAccessIssue]
        with override("en"):
            context = product_navigation(request)

        self.assertEqual(context["header_categories"][0]["name"], "Light")
        self.assertEqual(context["header_categories"][0]["url"], "/en/catalog/light/")
        self.assertEqual(
            context["header_categories"][0]["subcategories"][0]["url"],
            "/en/catalog/light/lasers/",
        )

    def test_product_navigation_uses_persian_names_and_urls(self):
        from django.test import RequestFactory
        from django.utils.translation import override

        from .context_processors import product_navigation

        request = RequestFactory().get("/fa/")
        request.LANGUAGE_CODE = "fa" # pyright: ignore[reportAttributeAccessIssue]
        with override("fa"):
            context = product_navigation(request)

        self.assertEqual(context["header_categories"][0]["name"], "نور")
        self.assertEqual(context["header_categories"][0]["url"], "/fa/catalog/noor/")
        self.assertEqual(
            context["header_categories"][0]["subcategories"][0]["url"],
            "/fa/catalog/noor/laser-ha/",
        )
