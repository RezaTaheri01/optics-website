# Optics Website — Master Roadmap

## Project
Multilingual industrial optics company catalog built with Django + Wagtail + PostgreSQL.

## Languages
- English (`en`)
- Persian (`fa`) with RTL support

## Catalog size
Under 50 products.

## Core inspiration
- **phy-labs** — homepage structure, product/catalog presentation, technical industrial feel
- **Veerayco** — About Us, Contact Us, successful partnerships/company presentation
- **Thorlabs** — product information architecture, technical specification presentation, documents, catalog navigation

> Inspiration is for information architecture, UX patterns, density, and visual direction—not for copying branding, text, assets, or proprietary design.

## Development constraints
- Windows 11
- Python 3.15.2
- Django 6.1.x
- Wagtail 8.1.x
- PostgreSQL
- 4 focused hours/day
- AI-assisted development

## Estimated effort
- MVP: ~60–70 focused hours
- Production-quality: ~85–120 focused hours
- At 4 h/day: ~21–30 working days for production quality

## Guiding architecture
- Wagtail Pages for marketing/content pages
- Wagtail Snippets/domain models for catalog entities
- PostgreSQL for relational catalog data
- Wagtail Images/Documents for media
- StreamField for editable page composition
- Wagtail localization for English/Persian
- QuoteRequest + QuoteRequestItem instead of ecommerce
- PostgreSQL/Wagtail search; no Elasticsearch initially

## Phase order
1. Project architecture
2. PostgreSQL
3. Multilingual foundation
4. Global settings
5. Wagtail page architecture
6. StreamField design system
7. Category system
8. Product model
9. Product specifications
10. Product images
11. Product documents
12. Product frontend
13. Search/filtering
14. Homepage
15. About Us
16. Partnerships
17. Contact
18. Quotation system
19. Wagtail admin UX
20. SEO
21. Accessibility
22. Performance
23. Security
24. Testing
25. Sample data
26. Responsive UI/design polish
27. Production deployment
28. Final QA

## Git strategy
Use Conventional Commits:
- `feat:`
- `fix:`
- `refactor:`
- `chore:`
- `test:`
- `perf:`
- `security:`
- `style:`

Current completed commit:
`chore: initialize Wagtail project`
