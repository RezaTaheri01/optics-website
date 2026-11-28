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
- [ ] Define blocks.
- [ ] Add validation.
- [ ] Add help text.
- [ ] Add image fields.
- [ ] Add CTA fields.
- [ ] Add to HomePage.
- [ ] Add to StandardPage.
- [ ] Test editing experience.
- [ ] Test English/Persian rendering.

## Acceptance criteria
An editor can substantially redesign the homepage using Wagtail without Python changes.

## Commit
`feat: add reusable Wagtail content blocks`
