# Phase 05 — Wagtail Page Architecture

## Goal

Build the website's page hierarchy, reusable page types, and navigation architecture using Wagtail.

The objective is to allow administrators to create, edit, organize, translate, and manage website pages through Wagtail Admin without developer assistance.

The architecture must support the company's bilingual English/Persian website and integrate with future product, service, quotation, newsletter, and news applications.

## Inspiration

- **Veerayco:** About Us, Contact Us, company story, partnerships, and corporate presentation.
- **phy-labs:** Homepage structure, product-oriented entry points, and industrial optics presentation.
- **Thorlabs:** Product navigation, technical information hierarchy, and clear global navigation.

## 1. Main Header Navigation

The website must include the following main navigation items:

| Order | Persian | English | URL / Destination |
|---|---|---|---|
| 1 | خانه | Home | `/en/` or `/fa/` |
| 2 | محصولات | Products | Products index |
| 3 | خدمات | Services | Services page |
| 4 | سفارشات | Orders / Request a Quote | Quotation page |
| 5 | خبرنامه | Newsletter | Newsletter page |
| 6 | درباره ما | About Us | About page |
| 7 | تماس با ما | Contact Us | Contact page |

### Navigation Requirements

- Navigation must be manageable through Wagtail Admin.
- Administrators must be able to add, edit, remove, reorder, and enable/disable navigation items.
- Navigation labels must support English and Persian.
- Navigation links must support internal pages and external URLs.
- Navigation must support optional dropdown/submenu items.
- The active page should be visually identifiable.
- Navigation must work correctly in both LTR and RTL layouts.
- Header navigation must be reusable across all website pages.

## 2. Page Types

### HomePage

Purpose: Main company landing page.

Responsibilities:
- Serve as the main entry point.
- Present the company and its core offerings.
- Provide entry points to products, services, quotations, and news.
- Display selected content from other website sections.

Only one HomePage should exist per language/site hierarchy.

### StandardPage

Purpose: Reusable general-purpose content page.

Responsibilities:
- Support ordinary company content.
- Support rich text and structured content.
- Include SEO fields.
- Support Wagtail localization.
- Be reusable for future informational pages.

### AboutPage

Purpose: Present the company.

Suggested content:
- Company introduction.
- Company history.
- Mission and vision.
- Expertise and capabilities.
- Industries served.
- Partnerships.
- Company image gallery.

### ContactPage

Purpose: Provide company contact information.

Suggested content:
- Contact details.
- Physical address.
- Telephone and email.
- Working hours.
- Map and geographic location.
- Contact form integration point.

Global company information must be retrieved from Global Site Settings rather than duplicated unnecessarily.

### ServicesPage

Purpose: Present the company's services.

Responsibilities:
- Introduce available services.
- Explain technical capabilities.
- Support images and structured content.
- Provide quotation/contact calls to action.

### ProductsPage

Purpose: Provide the product catalog entry point.

Responsibilities:
- Integrate with the future Catalog application.
- Display product categories.
- Provide product discovery and navigation.
- Link to individual product pages.

Do not implement the product catalog or product models in this phase.

### QuotePage

Purpose: Provide the quotation/request workflow entry point.

Responsibilities:
- Provide access to the quotation request form.
- Explain the quotation process.
- Integrate with the future Quotes application.

Do not implement quotation processing in this phase.

### NewsletterPage

Purpose: Provide the newsletter subscription entry point.

Responsibilities:
- Explain the newsletter.
- Provide an email subscription form integration point.
- Integrate with the future Newsletter application.

Do not implement subscription processing in this phase.

### NewsIndexPage

Purpose: Provide the news and articles entry point.

Responsibilities:
- Display published news and articles.
- Provide access to individual articles.
- Integrate with the future News application.

Do not implement news models or article functionality in this phase.

## 3. Suggested Page Hierarchy

```text
Root
│
├── HomePage (English)
│   ├── AboutPage
│   ├── ProductsPage
│   ├── ServicesPage
│   ├── QuotePage
│   ├── NewsletterPage
│   ├── NewsIndexPage
│   └── ContactPage
│
└── HomePage (Persian)
    ├── AboutPage
    ├── ProductsPage
    ├── ServicesPage
    ├── QuotePage
    ├── NewsletterPage
    ├── NewsIndexPage
    └── ContactPage
```

English and Persian pages must use Wagtail's native localization and translation relationships.

The actual Wagtail tree and locale root configuration must be compatible with the existing Phase 03 multilingual implementation.

## 4. Homepage Content Sections

The HomePage must be designed to support the following content sections.

Actual section implementation and visual design will be completed in Phase 06 and Phase 14.

1. Hero / Main Banner
2. Featured Products
3. Product Categories
4. Services Overview
5. Company Introduction
6. Featured News and Articles
7. Partnerships
8. Newsletter Subscription
9. Contact Information / Contact CTA
10. Request a Quote CTA

Homepage sections should link to their corresponding dedicated pages.

## 5. Header and Footer Navigation Management

### Header

- Wagtail-managed navigation.
- Bilingual labels.
- Internal and external links.
- Optional dropdown menus.
- Custom ordering.
- Enable/disable individual items.
- Active page indication.
- Responsive navigation integration point.

### Footer

- Wagtail-managed footer links.
- Bilingual labels.
- Internal and external links.
- Custom ordering.
- Enable/disable individual items.
- Reuse Global Site Settings for company contact details and social links.

Avoid hardcoding navigation labels and destinations into templates.

## 6. SEO

Use Wagtail's built-in SEO functionality.

Required fields and behavior:
- SEO title.
- Search description.
- Page slug.
- Show in menus.
- Canonical URL integration point.
- Correct language-specific metadata.
- Appropriate page titles and heading hierarchy.

Global SEO defaults must come from Phase 04 Global Site Settings.

## 7. Wagtail Configuration

- Configure parent and child page restrictions.
- Configure allowed page types.
- Configure unique and meaningful slugs.
- Configure page-specific editing panels.
- Configure page previews.
- Support English/Persian translations.
- Preserve existing HomePage and migration history.
- Ensure pages are editable through Wagtail Admin.
- Avoid implementing future application models prematurely.

## 8. Application Integration

The following applications will be integrated in later phases:

| Application / Feature | Planned Phase |
|---|---|
| Catalog / Products | Phases 07–12 |
| Homepage content and StreamField | Phases 06 and 14 |
| About page content | Phase 15 |
| News and Articles | Phase 15A |
| Newsletter subscriptions | Phase 15A |
| Partnerships | Phase 16 |
| Contact page functionality | Phase 17 |
| Quotation workflow | Phase 18 |
| Navigation and Admin UX refinement | Phase 19 |
| SEO implementation | Phase 20 |

Phase 05 establishes page types and integration points only.

## 9. Tasks Checklist

### Page Models

- [ ] Inspect existing HomePage model and migrations.
- [ ] Preserve existing homepage and localization data.
- [ ] Create/refine HomePage.
- [ ] Create StandardPage.
- [ ] Create AboutPage.
- [ ] Create ContactPage.
- [ ] Create ServicesPage.
- [ ] Create ProductsPage integration point.
- [ ] Create QuotePage integration point.
- [ ] Create NewsletterPage integration point.
- [ ] Create NewsIndexPage integration point.

### Page Hierarchy

- [ ] Configure parent/child restrictions.
- [ ] Configure allowed child page types.
- [ ] Configure page slugs.
- [ ] Ensure correct locale hierarchy.
- [ ] Test page creation through Wagtail Admin.

### Navigation

- [ ] Implement Wagtail-managed header navigation.
- [ ] Support English/Persian labels.
- [ ] Support internal and external links.
- [ ] Support dropdown/submenu items.
- [ ] Support ordering.
- [ ] Support enabling/disabling items.
- [ ] Integrate header navigation into the base template.
- [ ] Integrate footer navigation with Global Site Settings or a dedicated navigation model.
- [ ] Test navigation in LTR and RTL.

### SEO and Preview

- [ ] Configure built-in SEO fields.
- [ ] Integrate global SEO defaults.
- [ ] Configure page previews.
- [ ] Test preview in both languages.
- [ ] Verify correct page titles and metadata.

### Localization

- [ ] Create English pages.
- [ ] Create Persian translations.
- [ ] Verify translation relationships.
- [ ] Verify language-specific slugs.
- [ ] Verify language switching between translated pages.
- [ ] Verify RTL/LTR rendering.

### Validation

- [ ] Test all page types through Wagtail Admin.
- [ ] Test parent/child restrictions.
- [ ] Test header navigation.
- [ ] Test footer navigation.
- [ ] Test internal and external links.
- [ ] Test page previews.
- [ ] Test empty optional fields.
- [ ] Run Django system checks.
- [ ] Verify no unintended migrations.
- [ ] Commit changes to Git.

## 10. Acceptance Criteria

Phase 05 is complete when:

1. All required page types are available in Wagtail Admin.
2. Editors can create and manage pages without developer assistance.
3. Page hierarchy and parent/child restrictions work correctly.
4. English and Persian translations work correctly.
5. Header navigation is manageable through Wagtail Admin.
6. Footer navigation is manageable through Wagtail Admin.
7. Navigation works correctly in LTR and RTL.
8. SEO fields and page previews work.
9. Existing Phase 03 localization and Phase 04 global settings remain functional.
10. Future application integration points are ready without prematurely implementing their functionality.

## Commit

```text
feat: add Wagtail page architecture
```