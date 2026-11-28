# Phase 09 — Technical Specifications

## Goal
Build flexible technical specifications without adding a database column for every possible optical parameter.

## Inspiration
- **Thorlabs:** technical specification tables are the primary inspiration.
- **phy-labs:** scientific/technical product presentation.

## Models

### SpecificationDefinition
- name
- slug
- unit
- value_type
- description

### CategorySpecification
- category
- definition
- sort_order
- required

### ProductSpecification
- product
- definition
- value

## Value types
- text
- integer
- decimal
- boolean

## Example
```text
Lasers
  Wavelength        nm      decimal
  Output Power      mW      decimal
  Beam Diameter     mm      decimal
  Divergence        mrad    decimal
```

## Product
```text
Wavelength = 532
Output Power = 100
Beam Diameter = 1.2
```

## Rules
- Do not put all specifications into one JSONField.
- Do not build a full unit conversion engine initially.
- Technical values are language-independent.
- Specification labels can be localized.

## Tasks
- [ ] Create definition model.
- [ ] Create category assignment model.
- [ ] Create product value model.
- [ ] Add validation.
- [ ] Add ordering.
- [ ] Add admin interface.
- [ ] Add inline editing where practical.
- [ ] Render technical table.
- [ ] Test different categories.
- [ ] Test missing optional values.

## Acceptance criteria
Editors can define category-specific technical specifications and populate products without code changes.

## Commit
`feat: add product specification system`
