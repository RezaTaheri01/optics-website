# Optics Website

Django and Wagtail project for a bilingual (English/Persian) optics and photonics website.

## Recent UI updates

- Responsive header with a Products dropdown generated from active main categories and subcategories in the catalog.
- Product navigation labels and links switch between English and Persian, with English slug fallback when Persian slugs are missing.
- Products menu is a native `<details>` disclosure for keyboard and touch interaction.
- Bilingual footer defaults for company intro, contact placeholders, quick links, and copyright; populated Site Settings values continue to take precedence.
- Responsive footer, category navigation panel, and catalog pages with focus-visible and reduced-motion refinements.
- Catalog links now use Persian slugs when present and safely fall back to English slugs.

## Category navigation

Create and activate categories in Wagtail Admin under **Categories**. The header's Products dropdown automatically uses the active two-level hierarchy. No navigation category names need to be hardcoded.

## Local verification

Run in the project's virtual environment:

```bash
python manage.py check
python manage.py test apps.catalog
python manage.py runserver
```

Then verify `/en/catalog/` and `/fa/catalog/`, and check the Products dropdown in both languages on desktop and mobile widths.

## Environment

Copy `.env.example` to `.env` and set your local database and secret configuration. In Windows PowerShell, use `Copy-Item .env.example .env`. The delivered ZIP intentionally excludes `.env` to avoid sharing environment credentials.

After installing dependencies, run `python manage.py migrate` before starting the server. In Wagtail Site Settings → Footer, set the Catalog quick link **Internal Django Route** to `catalog:index` (leave Internal Page and External URL empty). Add Persian labels in `Persian Label` for translated quick links. Internal Wagtail pages automatically link to their active-language translation when available.
