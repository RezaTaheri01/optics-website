# Phase 03 — Multilingual Foundation

## Goal
Build English/Persian localization correctly before catalog content is created.

## Inspiration
- **Wagtail localization patterns:** source of implementation.
- **Veerayco:** corporate content should work naturally in both languages.
- **phy-labs:** product content should remain structured and consistent.

## Languages
- English: `en`
- Persian: `fa`

## Architecture
Use Wagtail's localization mechanisms rather than a custom `language` field.

One logical product/category should have localized editorial fields, not duplicated independent products.

Technical values remain language-independent:
```text
Wavelength = 532 nm
Power = 100 mW
```

Names/descriptions are localized.

## Tasks
- [ ] Configure locales.
- [ ] Set English as default.
- [ ] Add Persian.
- [ ] Configure translated pages.
- [ ] Configure language-aware URLs.
- [ ] Create language switcher.
- [ ] Add RTL handling.
- [ ] Add `dir="rtl"` behavior for Persian.
- [ ] Test navigation.
- [ ] Test 404 pages.
- [ ] Test translated homepage.
- [ ] Test translated content.

## RTL requirements
- Logical CSS properties where possible.
- Avoid hard-coded left/right for layout.
- Test navigation, tables, forms, cards, breadcrumbs, and quote basket in RTL.

## Acceptance criteria
- English site works.
- Persian site works.
- Switching language preserves context when translation exists.
- RTL layout is structurally correct.

## Commit
`feat: add multilingual site foundation`
