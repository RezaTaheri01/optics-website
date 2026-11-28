# Phase 11 — Product Documents

## Goal
Provide technical documents directly from product pages.

## Inspiration
- **Thorlabs:** datasheet/manual/document access.
- **phy-labs:** technical product documentation.

## Model
`ProductDocument`
- product
- document
- title
- document_type
- description
- sort_order

## Types
- Datasheet
- Manual
- CAD
- Certificate
- Brochure
- Other

## Tasks
- [ ] Use Wagtail Documents.
- [ ] Create relationship model.
- [ ] Add InlinePanel.
- [ ] Add document type.
- [ ] Add download links.
- [ ] Display file type/size where useful.
- [ ] Validate supported file types.
- [ ] Test permissions.
- [ ] Test downloads.

## Acceptance criteria
An editor can upload/choose a document and attach it to a product.

## Commit
`feat: add product documents`
