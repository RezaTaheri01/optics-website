# Phase 06 — StreamField Design System

## Goal
Make marketing pages flexible without requiring code changes.

## Inspiration
- **phy-labs:** modular scientific/industrial homepage sections.
- **Veerayco:** corporate storytelling sections.
- **Thorlabs:** product/category CTA patterns.

## Blocks
- HeroBlock
- RichTextBlock
- ImageTextBlock
- CategoryShowcaseBlock
- ProductShowcaseBlock
- PartnershipBlock
- ApplicationBlock
- StatisticsBlock
- LogoGridBlock
- CallToActionBlock
- QuoteRequestCTA

## HeroBlock
Fields:
- Eyebrow
- Heading
- Description
- Image
- Primary CTA
- Secondary CTA

## Rules
- Blocks must be reusable.
- Avoid business logic in blocks.
- Avoid arbitrary HTML injection.
- Use Wagtail image/document chooser fields.
- Keep block names editor-friendly.

## Tasks
- [x] Define blocks.
- [x] Add validation.
- [x] Add help text.
- [x] Add image fields.
- [x] Add CTA fields.
- [x] Add to HomePage.
- [x] Add to StandardPage.
- [x] Test editing experience.
- [x] Test English/Persian rendering.

## Acceptance criteria
An editor can substantially redesign the homepage using Wagtail without Python changes.

## Commit
`feat: add reusable Wagtail content blocks`
