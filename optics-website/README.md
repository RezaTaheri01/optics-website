# Optics Website

A bilingual English/Persian Django + Wagtail website for an optics and photonics company.

The project keeps the existing Wagtail content model and catalog architecture while adding a cleaner presentation layer, centralized localization, SEO metadata, responsive behavior, accessibility improvements, and production-oriented configuration.

## Stack

- Python
- Django 6.1
- Wagtail 8.1
- PostgreSQL
- Django templates
- Vanilla JavaScript
- CSS
- Docker / Gunicorn

## Project structure

```text
config/                 Django settings, URLs, WSGI, SEO endpoints
home/                   Wagtail homepage
pages/                  Wagtail page types and StreamField blocks
apps/catalog/           Categories, products, specifications, images
apps/site_settings/     Site-wide Wagtail settings and navigation
apps/quotes/            Quote app integration point
apps/partnerships/      Partnership app integration point
apps/news/              News app integration point
apps/newsletter/        Newsletter app integration point
search/                 Site and product search
templates/              Shared templates and catalog components
static/                 CSS and JavaScript
locale/                 English/Persian Django translation catalogs
media/                  Existing required media assets
docker-entrypoint.sh    Production startup script
```

## Languages

The public site supports:

- English (`en`)
- Persian (`fa`)
- LTR and RTL layouts

Static interface text uses Django i18n (`{% trans %}`, `{% blocktrans %}`, `gettext`) rather than duplicated English/Persian branches in templates.

Dynamic catalog and site-setting content remains bilingual in the database, with a consistent language fallback:

1. Requested language value.
2. Other language value when the requested value is empty.

Translation catalogs live in:

```text
locale/
├── en/LC_MESSAGES/django.po
├── en/LC_MESSAGES/django.mo
├── fa/LC_MESSAGES/django.po
└── fa/LC_MESSAGES/django.mo
```

### Translation workflow

After changing translatable Python or template strings:

```bash
python manage.py makemessages -l en -l fa
```

Update the `.po` files, then compile them:

```bash
python manage.py compilemessages
```

The repository already contains compiled catalogs.

## Local development

Create an environment:

```bash
python -m venv .venv
```

Activate it and install dependencies:

```bash
pip install -r requirements.txt
```

Create the environment file:

```bash
cp .env.example .env
```

Set a real local `DJANGO_SECRET_KEY` and PostgreSQL credentials.

Run migrations:

```bash
python manage.py migrate
```

Check the project:

```bash
python manage.py check
```

Run tests:

```bash
python manage.py test
```

Start the development server:

```bash
python manage.py runserver
```

The localized catalog is available at:

```text
/en/catalog/
/fa/catalog/
```

## Docker

The production image uses:

- Python 3.14
- Gunicorn
- a non-root `wagtail` user
- PostgreSQL through environment variables
- runtime migrations and static collection

Build:

```bash
docker build -t optics-website .
```

Run with the required environment variables:

```bash
docker run --env-file .env -p 8000:8000 optics-website
```

The container expects production settings:

```text
DJANGO_SETTINGS_MODULE=config.settings.production
```

Do not bake secrets into the image.

For production deployments, database migrations should normally be handled as a release/deployment step rather than relying on application startup.

## Environment variables

See `.env.example`.

Required production values include:

- `DJANGO_SECRET_KEY`
- `DJANGO_ALLOWED_HOSTS`
- `WAGTAILADMIN_BASE_URL`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_HOST`
- `POSTGRES_PORT`

Optional security settings include:

- `DJANGO_CSRF_TRUSTED_ORIGINS`
- `DJANGO_SECURE_SSL_REDIRECT`
- `DJANGO_SECURE_HSTS_SECONDS`
- `DJANGO_SECURE_HSTS_PRELOAD`

Never commit `.env`.

## SEO

The site provides:

- localized `<title>` and descriptions
- canonical URLs
- English/Persian `hreflang`
- `x-default` where both catalog language URLs exist
- Open Graph metadata
- Twitter/X card metadata
- favicon support
- Organization JSON-LD
- WebSite JSON-LD
- Product JSON-LD without fabricated pricing/review data
- XML sitemap at `/sitemap.xml`
- robots.txt at `/robots.txt`
- `noindex` behavior for search results and error pages
- Wagtail and catalog URLs in the sitemap
- Wagtail language alternates

SEO images use Wagtail renditions rather than original full-size files.

## Catalog

The existing catalog architecture is preserved:

- two-level category hierarchy
- active/inactive categories
- English/Persian names and slugs
- English/Persian descriptions
- category images
- product SKUs
- active/featured products
- primary and additional product images
- technical specification definitions
- typed specification validation
- bilingual SEO fields

Catalog queries use `select_related`, `prefetch_related`, and targeted indexes where appropriate.

## Search

The search endpoint combines:

- Wagtail page search
- active catalog products

Product search covers SKU, bilingual names, and short descriptions.

Search results are paginated and marked `noindex`.

## Accessibility

The shared UI includes:

- semantic landmarks
- skip navigation
- visible keyboard focus
- accessible forms
- keyboard-friendly product navigation
- keyboard and touch-friendly product galleries
- accessible carousel controls
- reduced-motion support
- descriptive image alternatives
- logical CSS properties for RTL
- appropriate ARIA usage

## Responsive behavior

The layout is designed for:

- 320px
- 375px
- 430px
- 768px
- 1024px
- 1440px
- 1920px

Both LTR and RTL layouts are supported.

## Static and media files

Development uses Django static serving.

Production uses:

```text
STATIC_ROOT=/app/staticfiles
MEDIA_ROOT=/app/media
```

Run:

```bash
python manage.py collectstatic
```

Media is application content and should be persisted separately in production when containers are ephemeral.

## Wagtail content

Use Wagtail Admin to manage:

- pages
- StreamField content
- categories
- products
- specifications
- images
- site settings
- navigation
- footer links
- SEO defaults

Do not hardcode product or company claims in templates.

## Testing

The test suite covers existing catalog model validation and adds coverage for:

- bilingual catalog navigation
- catalog pages
- Persian product rendering
- Persian slug fallback
- sitemap and robots endpoints
- specification validation, including negative integers

Run:

```bash
python manage.py test
```

## Production verification

Before deployment:

```bash
python manage.py check --deploy --settings=config.settings.production
python manage.py migrate --settings=config.settings.production
python manage.py collectstatic --noinput --settings=config.settings.production
python manage.py test --settings=config.settings.development
```

Also verify:

- HTTPS redirect behavior
- allowed hosts
- CSRF trusted origins
- Wagtail admin access
- PostgreSQL connectivity
- persistent media storage
- `/sitemap.xml`
- `/robots.txt`
- English and Persian pages
- Open Graph previews
- product structured data
- responsive layouts

## Existing migrations

Historical migrations are intentionally preserved.

A new catalog migration adds justified database indexes for common category/product listing queries.

Do not delete or squash historical migrations unless a separate migration strategy is planned and tested.

## Security notes

The delivered source does not include `.env` or runtime credentials.

Production settings enforce:

- `DEBUG=False`
- secure session cookies
- secure CSRF cookies
- HTTPS redirect by default
- HSTS
- content-type sniffing protection
- restrictive referrer policy
- cross-origin opener policy
- `X-Frame-Options: DENY`

Review CSP and deployment-specific proxy settings before enabling a strict site-wide policy.


## Refactor notes (December 2026)

- Fixed category showcase rendering for top-level categories that have no parent.
- Fixed product showcase rendering for products attached directly to a top-level category.
- Improved shared color tokens and global typography/button styling.
- Refined home hero, header, and product navigation styling toward a clean scientific equipment catalog.
- Removed the local `.env` from the cleaned package. Recreate it from `.env.example` and use your own secrets.

**Validation note:** automated Django checks could not be run in the current environment because Django is not installed here. Run `python manage.py check` and `python manage.py test` inside your project's virtual environment after installing requirements.
