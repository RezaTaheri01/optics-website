# Phase 08 — Product Model

## Goal
Create the core product entity.

## Inspiration
- **Thorlabs:** technical product detail architecture.
- **phy-labs:** product-focused catalog presentation.
- **Veerayco:** clean company product presentation.

## Product fields
- SKU
- Name
- Slug
- Short description
- Description
- Category
- Featured
- Active
- Sort order
- Created at
- Updated at
- SEO metadata

## Rules
- SKU is stable and unique.
- Product identity is not its translated name.
- Products are not duplicated just because the language changes.
- Keep catalog data structured.

## Tasks
- [ ] Create Product model.
- [ ] Add constraints.
- [ ] Add category relationship.
- [ ] Add status fields.
- [ ] Add ordering.
- [ ] Add admin UI.
- [ ] Add product listing.
- [ ] Add search fields.
- [ ] Add localization.
- [ ] Add SEO.

## Acceptance criteria
An editor can create a product, assign it to a category, publish it, and access a stable product URL.

## Commit
`feat: add product catalog model`
