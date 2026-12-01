"""Regression tests for the audit/redesign pass (shared helpers, i18n, search,
pagination, StreamField showcases, dark-mode shell and error pages)."""

from django.template import Context, Template
from django.template.loader import render_to_string
from django.test import RequestFactory, TestCase
from django.utils import translation
from wagtail.models import Page, Site

from apps.catalog.models import Category, Product
from pages.blocks import CategoryShowcaseBlock, ProductShowcaseBlock


class CatalogFixtureMixin:
    def setUp(self):
        root = Page.get_first_root_node()
        Site.objects.update_or_create(
            hostname="testserver",
            defaults={"root_page": root, "is_default_site": True},
        )
        self.main = Category.objects.create(
            name_en="Optics", name_fa="اپتیک", slug_en="optics", slug_fa="aptek", active=True
        )
        self.sub = Category.objects.create(
            name_en="Mirrors",
            name_fa="آینه‌ها",
            slug_en="mirrors",
            slug_fa="ayeneha",
            parent=self.main,
            active=True,
        )
        self.inactive_sub = Category.objects.create(
            name_en="Hidden",
            name_fa="پنهان",
            slug_en="hidden",
            slug_fa="penhan",
            parent=self.main,
            active=False,
        )
        self.product = Product.objects.create(
            sku="MIR-001",
            category=self.sub,
            name_en="Laser Mirror",
            name_fa="آینه لیزری",
            slug_en="laser-mirror",
            slug_fa="ayene-lizari",
            short_description_en="A precision mirror.",
            short_description_fa="یک آینه دقیق.",
            description_en="<p>Coated for <b>1064 nm</b>.</p>",
            description_fa="<p>پوشش برای <b>۱۰۶۴</b>.</p>",
            active=True,
        )


class LanguageSwitcherTests(CatalogFixtureMixin, TestCase):
    def test_product_page_links_to_every_language_version(self):
        response = self.client.get("/en/catalog/optics/mirrors/laser-mirror/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="/fa/catalog/aptek/ayeneha/ayene-lizari/"')
        self.assertContains(response, 'hreflang="fa"')
        self.assertContains(response, 'hreflang="x-default"')

    def test_language_links_tag_marks_current_language(self):
        request = RequestFactory().get("/fa/catalog/")
        with translation.override("fa"):
            output = Template(
                "{% load core_tags %}{% language_links as langs %}"
                "{% for l in langs %}{{ l.code }}:{{ l.is_current }};{% endfor %}"
            ).render(Context({"request": request}))
        self.assertIn("fa:True;", output)
        self.assertIn("en:False;", output)


class SearchTests(CatalogFixtureMixin, TestCase):
    def test_legacy_search_url_redirects_and_keeps_query(self):
        response = self.client.get("/search/?query=mirror")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], "/en/search/?query=mirror")

    def test_persian_search_is_localized(self):
        response = self.client.get("/fa/search/", {"query": "آینه"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'lang="fa"')
        self.assertContains(response, "/fa/catalog/aptek/ayeneha/ayene-lizari/")
        self.assertContains(response, "نتیجه")
        self.assertContains(response, 'content="noindex, follow"')

    def test_search_hides_products_in_inactive_categories(self):
        Product.objects.create(
            sku="HID-1",
            category=self.inactive_sub,
            name_en="Hidden mirror",
            name_fa="آینه پنهان",
            slug_en="hidden-mirror",
            slug_fa="ayene-penhan",
            active=True,
        )
        response = self.client.get("/en/search/", {"query": "mirror"})
        self.assertContains(response, "Laser Mirror")
        self.assertNotContains(response, "Hidden mirror")


class ListingAndDetailTests(CatalogFixtureMixin, TestCase):
    def test_subcategory_is_paginated(self):
        for index in range(13):
            Product.objects.create(
                sku=f"P-{index:02d}",
                category=self.sub,
                name_en=f"Prism {index}",
                name_fa=f"منشور {index}",
                slug_en=f"prism-{index}",
                slug_fa=f"manshoor-{index}",
                active=True,
            )
        first = self.client.get("/en/catalog/optics/mirrors/")
        self.assertEqual(first.status_code, 200)
        self.assertEqual(len(first.context["page_obj"].object_list), 12)
        self.assertTrue(first.context["is_paginated"])
        self.assertContains(first, "?page=2")

        second = self.client.get("/en/catalog/optics/mirrors/?page=2")
        self.assertEqual(len(second.context["page_obj"].object_list), 2)
        self.assertContains(second, 'content="noindex, follow"')

        # Out-of-range and malformed page numbers fall back gracefully.
        self.assertEqual(self.client.get("/en/catalog/optics/mirrors/?page=99").status_code, 200)
        self.assertEqual(self.client.get("/en/catalog/optics/mirrors/?page=abc").status_code, 200)

    def test_rich_text_description_is_rendered_not_escaped(self):
        response = self.client.get("/en/catalog/optics/mirrors/laser-mirror/")
        self.assertContains(response, "<b>1064 nm</b>", html=False)
        self.assertNotContains(response, "&lt;b&gt;")

    def test_product_detail_exposes_related_products(self):
        response = self.client.get("/en/catalog/optics/mirrors/laser-mirror/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("related_products", response.context)

    def test_inactive_subcategory_returns_404(self):
        response = self.client.get("/en/catalog/optics/hidden/")
        self.assertEqual(response.status_code, 404)


class ShowcaseBlockTests(CatalogFixtureMixin, TestCase):
    def test_category_showcase_skips_inactive_categories(self):
        block = CategoryShowcaseBlock()
        value = block.to_python(
            {"heading": "Categories", "categories": [self.main.pk, self.inactive_sub.pk, self.sub.pk]}
        )
        with translation.override("en"):
            items = block.get_context(value)["items"]
        self.assertEqual([item["name"] for item in items], ["Optics", "Mirrors"])
        self.assertEqual(items[1]["url"], "/en/catalog/optics/mirrors/")

    def test_product_showcase_skips_inactive_products(self):
        inactive = Product.objects.create(
            sku="OFF-1",
            category=self.sub,
            name_en="Retired",
            name_fa="بازنشسته",
            slug_en="retired",
            slug_fa="retired-fa",
            active=False,
        )
        block = ProductShowcaseBlock()
        value = block.to_python({"heading": "Products", "products": [inactive.pk, self.product.pk]})
        with translation.override("fa"):
            items = block.get_context(value)["items"]
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["url"], "/fa/catalog/aptek/ayeneha/ayene-lizari/")


class ThemeAndShellTests(CatalogFixtureMixin, TestCase):
    def test_dark_mode_bootstrap_and_toggle_are_rendered(self):
        response = self.client.get("/en/catalog/")
        self.assertContains(response, 'localStorage.getItem("theme")')
        self.assertContains(response, "prefers-color-scheme: dark")
        self.assertContains(response, "data-theme-toggle")
        self.assertContains(response, "js/theme.js")
        self.assertNotContains(response, "js/config.js")

    def test_skip_link_precedes_header(self):
        content = self.client.get("/en/catalog/").content.decode()
        self.assertLess(content.index('class="skip-link"'), content.index('class="site-header"'))

    def test_persian_pages_are_rtl_and_translated(self):
        response = self.client.get("/fa/catalog/")
        self.assertContains(response, 'dir="rtl"')
        self.assertContains(response, "رفتن به محتوای اصلی")  # "Skip to content"

    def test_500_template_follows_active_language(self):
        with translation.override("fa"):
            html = render_to_string("500.html")
        self.assertIn('lang="fa"', html)
        self.assertIn('dir="rtl"', html)

    def test_404_page_uses_translated_title(self):
        response = self.client.get("/fa/no-such-page/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "صفحه پیدا نشد", status_code=404)


class ContentPageBodyTests(TestCase):
    def test_about_page_renders_streamfield_body(self):
        from pages.models import AboutPage

        root = Page.get_first_root_node()
        about = AboutPage(title="About", slug="about-test")
        about.body = [("rich_text", "<p>Founded in 1999.</p>")]
        root.add_child(instance=about)
        Site.objects.update_or_create(
            hostname="testserver",
            defaults={"root_page": about, "is_default_site": True},
        )
        response = self.client.get("/en/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Founded in 1999.")
