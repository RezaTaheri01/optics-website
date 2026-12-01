# Phase 13 — Search and Filtering

## Goal
Make a catalog of fewer than 50 products easy to search.

## Inspiration
- **Thorlabs:** structured catalog navigation and technical discovery.
- **phy-labs:** simple product discovery.

## Search fields
- Product name
- SKU
- Short description
- Description
- Category
- Potentially specification values

## Tasks
- [ ] Configure Wagtail/PostgreSQL search.
- [ ] Add search page.
- [ ] Add category filters.
- [ ] Add pagination if needed.
- [ ] Add empty result state.
- [ ] Add search query persistence.
- [ ] Add mobile search UX.

## Rule
Do not add Elasticsearch/OpenSearch at this scale.

## Acceptance criteria
A visitor can find a product by name or SKU quickly.

## Commit
`feat: add catalog search and filtering`
