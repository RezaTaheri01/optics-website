# Phase 10 — Product Images

## Goal
Build product galleries using Wagtail's image system.

## Inspiration
- **Thorlabs:** product imagery should clearly support technical evaluation.
- **phy-labs:** product-first visual presentation.

## Model
`ProductImage`
- product
- image
- caption
- sort_order
- primary

## Tasks
- [ ] Use Wagtail Image.
- [ ] Create ProductImage relation.
- [ ] Add InlinePanel.
- [ ] Add primary image.
- [ ] Add captions.
- [ ] Add ordering.
- [ ] Build gallery.
- [ ] Add responsive renditions.
- [ ] Add lazy loading.
- [ ] Add alt text.
- [ ] Test mobile gallery.

## Acceptance criteria
Each product can have multiple images with one primary image.

## Commit
`feat: add product image galleries`
