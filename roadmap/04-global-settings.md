# Phase 04 — Global Site Settings

## Goal
Centralize company-wide configuration in Wagtail.

## Inspiration
- **Veerayco:** company/contact/footer information.
- **phy-labs:** global branding and contact presentation.
- **Thorlabs:** consistent header/footer information.

## Settings
### Company
- Company name
- Legal name
- Logo
- Favicon
- Company description
- Phone
- Email
- Address
- Working hours
- Default quotation email

### Social
- LinkedIn
- Instagram
- Telegram
- Other required networks

### SEO
- Default title
- Default description
- Default social image

### Footer
- Footer description
- Footer links
- Copyright

## Tasks
- [x] Create Wagtail settings models.
- [x] Register settings.
- [x] Add admin panels.
- [x] Make relevant fields translatable where appropriate.
- [x] Expose settings through templates.
- [x] Build global header/footer partials.
- [x] Test settings in both locales.

## Rule
Do not duplicate global company data across individual pages.

## Acceptance criteria
An editor can update company contact information once and see it reflected everywhere.

## Commit
`feat: add global site settings`
