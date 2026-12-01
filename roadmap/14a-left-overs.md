# Remaining work: Phases 0–14

## Phase 05: Pages
- [ ] Improve active navigation for nested pages
      Today aria-current only marks an exact URL match, so on
      /en/catalog/optics/mirrors/ the "Products" item is not highlighted.
      Fix: also mark the item when request.path starts with its URL (not for Home).
- [ ] Verify page-specific SEO metadata in both languages
      Add tests that an About/Standard page in en and fa renders its own
      <title>, meta description, canonical and hreflang (currently only
      product pages are covered).
- [ ] Decide on the ProductsPage integration point
      The catalog is served by Django views at /<lang>/catalog/, not by a
      Wagtail page. Either drop this task or add a lightweight ProductsPage
      that redirects to the catalog so editors can link to it from navigation.
- [ ] Tick as done: "Implement Products category dropdown"
      (done: the Products mega menu with image previews)
- [ ] Tick as done: "Integrate and validate global SEO defaults"
      (done: site-settings SEO title/description/image are used as fallbacks)
- [ ] Move to their own phases (not part of 0–10):
      QuotePage → Phase 18, NewsletterPage + NewsIndexPage → Phase 15A

## Phase 10: Images (built; only the checklist and two checks are left)
- [ ] Tick as done: Use Wagtail Image
- [ ] Tick as done: Create ProductImage relation
- [ ] Tick as done: Add InlinePanel
- [ ] Tick as done: Add primary image
- [ ] Tick as done: Add captions (English and Persian)
- [ ] Tick as done: Build gallery (thumbnails, keyboard, aria-pressed)
- [ ] Tick as done: Add responsive renditions (480/800/1200 srcset)
- [ ] Tick as done: Add lazy loading
- [ ] Add ordering: works through a numeric sort_order field.
      Optional: switch ProductImage to Wagtail's Orderable for drag-and-drop
      ordering in the admin (needs a migration).
- [ ] Add alt text: the main image uses the product name and the others use
      the caption. Optional: add a dedicated alt_en / alt_fa field so
      captions and alt text can differ.
- [ ] Test mobile gallery: check the product page at 320–430px in a real
      browser (en and fa). Optional: add swipe between images.

## Housekeeping
- [ ] Update roadmap/README.md "Current status": note that the audit,
      cleanup, redesign, SEO and responsive pass (the old "Next" item) is
      complete, then set the next item (e.g. Phase 13 Search or Phase 14 Homepage)
- [ ] Review the Persian translations (locale/fa/LC_MESSAGES/django.po)
- [ ] Rotate the secrets from the old .env that was in the original upload
