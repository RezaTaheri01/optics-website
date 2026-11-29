# Phase 05 — Wagtail Page Architecture

## Goal

Establish the website's page hierarchy, reusable page types, and navigation architecture using Wagtail.

The objective is to allow administrators to create, edit, organize, translate, and manage website pages through Wagtail Admin.

The architecture supports the company's bilingual English/Persian website and provides integration points for future product, service, quotation, newsletter, and news applications.

## Inspiration

- **Veerayco:** About Us, Contact Us, company story, partnerships, and corporate presentation.
- **phy-labs:** Homepage structure, product-oriented entry points, and industrial optics presentation.
- **Thorlabs:** Product navigation, technical information hierarchy, and clear global navigation.

---

## 1. Main Header Navigation

The website uses the following main navigation items:

| Order | Persian | English | Destination |
|---|---|---|---|
| 1 | خانه | Home | Localized HomePage |
| 2 | محصولات | Products | Future Products index |
| 3 | خدمات | Services | ServicesPage |
| 4 | سفارشات | Request a Quote | Future QuotePage |
| 5 | خبرنامه | Newsletter | Future NewsletterPage |
| 6 | درباره ما | About Us | AboutPage |
| 7 | تماس با ما | Contact Us | ContactPage |

### Navigation implementation

The main navigation is managed through Wagtail Global Site Settings.

`NavigationItemBlock` supports:

- English and Persian labels.
- Internal Wagtail page selection.
- External URL selection.
- Enable/disable control.
- Ordering through StreamField.
- Validation requiring exactly one destination.

The header template supports:

- Localized navigation labels.
- Internal and external links.
- Disabled-item filtering.
- Active-page indication.
- English/Persian language switching.
- Localized homepage logo link.

### Products dropdown

Products is intentionally excluded from the generic `NavigationItemBlock`.

Its dropdown will be generated dynamically from the Catalog application's `Category` model in Phase 07.

Expected structure:

```text
Products
├── Category A
│   ├── Subcategory A1
│   └── Subcategory A2
└── Category B
    ├── Subcategory B1
    └── Subcategory B2
```

Only categories and subcategories will appear in the dropdown, not individual products.

Services remains a simple navigation link without a dropdown.

### Navigation limitations and future improvements

- Products dropdown implementation is deferred to Phase 07.
- Active-page indication currently identifies the exact linked page, not its parent when viewing nested pages.
- More advanced dropdown and responsive navigation behavior can be refined in later UI phases.

---

## 2. Page Types

### HomePage

**Purpose:** Main company landing page.

The existing HomePage model and migration history are preserved.

Responsibilities:

- Serve as the main entry point.
- Present the company and its core offerings.
- Provide entry points to products, services, quotations, and news.
- Display selected content from other website sections.

The actual homepage content and StreamField sections will be implemented in Phases 06 and 14.

### StandardPage

**Purpose:** Reusable general-purpose content page.

Implemented using `pages.StandardPage`.

Current StreamField blocks:

- Heading (`CharBlock`)
- Paragraph (`RichTextBlock`)

Responsibilities:

- Support ordinary company content.
- Allow editors to add heading and paragraph blocks.
- Support Wagtail localization.
- Allow nested StandardPage children.
- Provide a reusable foundation for future informational pages.

Additional content blocks will be introduced in Phase 06.

### AboutPage

**Purpose:** Present the company.

Implemented as a dedicated Wagtail page type.

Suggested future content:

- Company introduction.
- Company history.
- Mission and vision.
- Expertise and capabilities.
- Industries served.
- Partnerships.
- Company image gallery.

Detailed content implementation belongs to Phase 15.

### ContactPage

**Purpose:** Provide company contact information.

Implemented as a dedicated Wagtail page type.

Future content and functionality:

- Contact details.
- Physical address.
- Telephone and email.
- Working hours.
- Map and geographic location.
- Contact form integration.

Global company information must be retrieved from Global Site Settings rather than duplicated unnecessarily.

Contact functionality belongs to Phase 17.

### ServicesPage

**Purpose:** Present the company's services.

Implemented as a dedicated Wagtail page type.

Future content:

- Service introductions.
- Technical capabilities.
- Images and structured content.
- Quotation and contact calls to action.

Detailed service content can be developed using the reusable blocks introduced in Phase 06.

### Future page integration points

The following page types are planned but are not implemented in Phase 05:

| Page type | Purpose | Planned integration |
|---|---|---|
| ProductsPage | Product catalog entry point | Catalog, Phases 07–12 |
| QuotePage | Quotation request entry point | Quotes, Phase 18 |
| NewsletterPage | Newsletter subscription entry point | Newsletter, Phase 15A |
| NewsIndexPage | News and articles entry point | News, Phase 15A |

These page types must be implemented alongside their corresponding application functionality, rather than creating premature placeholder models.

---

## 3. Page Hierarchy

The implemented page restrictions are:

```text
Root
│
├── HomePage (English)
│   ├── AboutPage
│   │   └── StandardPage
│   ├── ServicesPage
│   │   └── StandardPage
│   ├── ContactPage
│   │   └── StandardPage
│   └── StandardPage
│       └── StandardPage
│
└── HomePage (Persian)
    └── Equivalent translated page hierarchy
```

### Page restrictions

`StandardPage` can be created under:

- HomePage
- StandardPage
- AboutPage
- ServicesPage
- ContactPage

`AboutPage`, `ServicesPage`, and `ContactPage` can be created under HomePage.

These three specialized page types allow StandardPage children.

English and Persian pages use Wagtail's native localization and translation relationships.

Separate English and Persian model classes or template files are not required.

---

## 4. Homepage Content Sections

The HomePage will eventually support:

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

Actual section implementation and visual design will be completed in Phases 06 and 14.

Homepage sections should link to their corresponding dedicated pages.

---

## 5. Header and Footer Navigation Management

### Header

Implemented through Global Site Settings.

Supported features:

- Wagtail-managed navigation.
- Bilingual labels.
- Internal and external links.
- Custom ordering.
- Enable/disable individual items.
- Active-page indication.
- Language switching.
- Responsive header layout.

Products dropdown will be implemented separately using catalog categories.

### Footer

Implemented through Global Site Settings.

`FooterLinkBlock` supports:

- English and Persian labels.
- Internal Wagtail page selection.
- External URL selection.
- Enable/disable individual items.
- Custom ordering.

The footer template also displays:

- Company information.
- Company descriptions.
- Contact details.
- Working hours.
- Geographic coordinates and map link.
- Social media links.
- Copyright information.

Global company information is reused from SiteSettings.

---

## 6. SEO

Wagtail's built-in Page SEO functionality is the foundation.

Available built-in page metadata includes:

- SEO title.
- Search description.
- Page slug.
- Menu visibility.
- Page-specific metadata.

Global SEO defaults are stored in Phase 04 Global Site Settings:

- English and Persian SEO titles.
- English and Persian SEO descriptions.
- Default SEO image.

Further SEO implementation, metadata integration, canonical URLs, and language-specific SEO validation belong to Phase 20.

---

## 7. Wagtail Configuration

Implemented:

- Created the `pages` application.
- Registered the application in Django settings.
- Created StandardPage.
- Created AboutPage.
- Created ContactPage.
- Created ServicesPage.
- Configured parent and child page restrictions.
- Added the StandardPage StreamField.
- Created page templates.
- Added the StandardPage editing panel.
- Tested page creation and previews through Wagtail Admin.
- Preserved existing HomePage and migration history.

The following templates exist:

```text
pages/
└── templates/
    └── pages/
        ├── standard_page.html
        ├── about_page.html
        ├── services_page.html
        └── contact_page.html
```

---

## 8. Application Integration

| Application / Feature | Planned Phase |
|---|---|
| Reusable StreamField blocks | Phase 06 |
| Catalog / Products | Phases 07–12 |
| Homepage content | Phase 14 |
| About page content | Phase 15 |
| News and Articles | Phase 15A |
| Newsletter subscriptions | Phase 15A |
| Partnerships | Phase 16 |
| Contact page functionality | Phase 17 |
| Quotation workflow | Phase 18 |
| Navigation and Admin UX refinement | Phase 19 |
| SEO implementation | Phase 20 |

Phase 05 establishes the page types and integration architecture without prematurely implementing future application functionality.

---

## 9. Tasks Checklist

### Page Models

- [x] Inspect existing HomePage model and migrations.
- [x] Preserve existing homepage and localization data.
- [x] Preserve existing HomePage implementation.
- [x] Create StandardPage.
- [x] Create AboutPage.
- [x] Create ContactPage.
- [x] Create ServicesPage.
- [ ] Create ProductsPage integration point in the Catalog phase. `Later`
- [ ] Create QuotePage integration point in the Quotes phase. `Later`
- [ ] Create NewsletterPage integration point in Phase 15A. `Later`
- [ ] Create NewsIndexPage integration point in Phase 15A. `Later`

### Page Hierarchy

- [x] Configure parent/child restrictions.
- [x] Configure allowed child page types.
- [x] Test page creation through Wagtail Admin.
- [x] Test page previews.
- [x] Verify English and Persian homepage integrity.

### Navigation

- [x] Implement Wagtail-managed header navigation.
- [x] Support English/Persian labels.
- [x] Support internal and external links.
- [x] Support ordering.
- [x] Support enabling/disabling items.
- [x] Validate navigation destinations.
- [x] Integrate header navigation into the base template.
- [x] Integrate footer navigation with Global Site Settings.
- [x] Support internal and external footer links.
- [x] Test navigation in LTR and RTL.
- [x] Test language switching.
- [x] Test active-page indication.
- [ ] Implement Products category dropdown in Phase 07. `Later`
- [ ] Improve active navigation indication for nested pages. `Later`

### SEO and Preview

- [x] Use Wagtail's built-in Page SEO functionality.
- [x] Preserve global SEO defaults from Phase 04.
- [x] Create page templates and previews.
- [ ] Integrate and validate global SEO defaults. `Later`
- [ ] Verify page-specific metadata in both languages. `Later`

### Localization

- [x] Preserve existing English and Persian homepages.
- [x] Use Wagtail's native localization.
- [x] Verify language switching.
- [x] Verify RTL/LTR rendering.
- [x] Test localized navigation labels.

### CSS and Layout

- [x] Establish separate CSS files for base styles.
- [x] Establish separate CSS files for layout components.
- [x] Establish separate CSS files for page styles.
- [x] Use vanilla CSS without a Sass compilation step.
- [x] Integrate base and layout stylesheets.
- [x] Test header and footer on desktop, tablet, and mobile.

### Validation

- [x] Test page types through Wagtail Admin.
- [x] Test parent/child restrictions.
- [x] Test header navigation.
- [x] Test footer navigation.
- [x] Test internal and external links.
- [x] Test page previews.
- [x] Test both language versions.
- [x] Run final Django system checks.
- [x] Verify no unintended migrations.
- [x] Verify database migration status.
- [x] Commit Phase 05 changes to Git.

---

## 10. Acceptance Criteria

Phase 05 is complete when:

1. The existing HomePage and migration history are preserved.
2. StandardPage, AboutPage, ContactPage, and ServicesPage are available in Wagtail Admin.
3. StandardPage supports Heading and Paragraph StreamField blocks.
4. Page hierarchy and parent/child restrictions work correctly.
5. English and Persian translations work correctly.
6. Header navigation is manageable through Wagtail Admin.
7. Footer navigation is manageable through Global Site Settings.
8. Internal and external navigation links work correctly.
9. Navigation works in both LTR and RTL layouts.
10. Header and footer are responsive.
11. Existing Phase 03 localization and Phase 04 global settings remain functional.
12. Future application integration points are documented and deferred to their appropriate phases.

---

## Commit

```text
feat: implement Wagtail page architecture
```

