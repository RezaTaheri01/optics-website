# Phase 07 — Category System

## Goal
Create the database-driven product category hierarchy.

## Inspiration
- **Thorlabs:** deep, predictable catalog navigation.
- **phy-labs:** scientific product grouping.
- **Veerayco:** simpler corporate presentation around products.

## Example
```text
Light
└── Lasers
    ├── Product A
    └── Product B
```

## Model
`Category`
- name
- slug
- description
- image
- parent
- sort_order
- active

## Relationship
```text
Category
└── children → Category
```

Products belong to a category.

## Tasks
- [x] Create Category model.
- [x] Add self-referencing parent.
- [x] Add validation.
- [x] Add ordering.
- [x] Add image.
- [x] Add description.
- [x] Add admin UI.
- [x] Add list/detail frontend.
- [x] Add breadcrumbs.
- [x] Add category navigation.
- [x] Test localized content.

## Recommendation
Allow the database structure to support arbitrary depth, but initially expose a two-level catalog UI. This avoids a future schema migration if the catalog grows.

## Acceptance criteria
Editors can create `Light > Lasers` and assign products to `Lasers`.

## Commit
`feat: add product category system`
