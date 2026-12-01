# Phase 09 — Technical Specifications

## Goal
Build flexible technical specifications without adding a database column for every possible optical parameter.

## Inspiration
- **Thorlabs:** Technical specification tables as the primary inspiration.
- **phy-labs:** Scientific and technical product presentation.

## Models

### SpecificationDefinition
- name
- name_fa
- slug
- unit
- value_type
- description
- description_fa

### ProductSpecification
- product
- definition
- value

## Value Types
- text
- integer
- decimal
- boolean

## Design
- Specifications are defined globally, not per category.
- Editors can create reusable specification definitions.
- Each product can independently select the specifications it needs.
- Specifications are assigned directly to products.
- No CategorySpecification model or category-based specification assignments.

## Example Definitions

| Specification | Unit | Type |
|---|---|---|
| Wavelength | nm | Decimal |
| Output Power | mW | Decimal |
| Beam Diameter | mm | Decimal |
| Divergence | mrad | Decimal |

## Example Product Values

**Nd:YAG Laser**

| Specification | Value |
|---|---|
| Wavelength | 532 nm |
| Output Power | 100 mW |
| Beam Diameter | 1.2 mm |

## Rules
- Do not put all specifications into one JSONField.
- Do not build a full unit conversion engine initially.
- Technical values are language-independent.
- Specification labels can be localized.
- Allow different products to use different specifications.
- Empty optional specification values are allowed.
- Validate values according to their defined value type.
- Prevent duplicate specification definitions on the same product.

## Tasks
- [x] Create SpecificationDefinition model.
- [x] Create ProductSpecification model.
- [x] Remove category-based specification system.
- [x] Add value type validation.
- [x] Add ordering.
- [x] Add Wagtail admin interface.
- [x] Add inline editing on products.
- [x] Add bilingual specification labels.
- [x] Render technical specification table.
- [x] Display units.
- [x] Display boolean values.
- [x] Make specification table responsive.
- [x] Add automated tests.
- [x] Test missing optional values.

## Acceptance Criteria
Editors can define reusable technical specifications globally and assign the appropriate specifications and values directly to each product without code changes or category restrictions.

## Commit
`feat: add product specification system`
