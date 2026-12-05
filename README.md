# Optics Website

A bilingual (English/Persian) product-catalog and company website for an optics and photonics business, built with **Django**, **Wagtail**, and **PostgreSQL**. The site supports RTL Persian pages, an editor-managed content system, and a technical product catalog.

> This is a catalog and company website, not an e-commerce checkout platform. The current quotation CTA uses email; a full quotation workflow is not implemented.

## Highlights

- **Bilingual UI:** English (`en`) and Persian (`fa`), including RTL layout and localized URLs.
- **Product catalog:** categories, subcategories, SKUs, product images, and typed technical specifications.
- **Content management:** Wagtail pages, reusable StreamField blocks, and editable site navigation/settings.
- **Search:** localized product and page search with pagination.
- **SEO:** localized metadata, canonical and `hreflang` links, Open Graph tags, JSON-LD, sitemap, and robots.txt.
- **Responsive UI:** mobile, tablet, and desktop layouts, with light/dark themes and accessibility considerations.
- **Deployment foundation:** PostgreSQL configuration and a Docker/Gunicorn production image.

## Tech stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Django 6.1 |
| CMS | Wagtail 8.1 |
| Database | PostgreSQL |
| Frontend | Django templates, CSS, vanilla JavaScript |
| Runtime | Gunicorn, Docker |

## Project structure

```text
config/                 Django settings, URLs, WSGI, SEO endpoints
apps/catalog/           Categories, products, images, specifications
apps/site_settings/     Global settings, navigation, footer content
apps/core/              Shared localization, SEO helpers, template tags
home/                   Wagtail homepage
pages/                  Wagtail page types and StreamField blocks
search/                 Product and page search
templates/              Shared templates and error pages
static/                 CSS, JavaScript, and frontend assets
locale/                 English and Persian translation catalogs
media/                  Existing media assets
scripts/                Developer utilities, including the i18n audit
roadmap/                Project implementation roadmap
```

## Quick start

### 1. Requirements

- Python 3.14 (matches the project Docker runtime)
- PostgreSQL
- `pip` and `venv`

### 2. Create an environment

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

On Windows, copy `.env.example` to `.env` manually or use `Copy-Item .env.example .env`. Update the database settings and set a unique `DJANGO_SECRET_KEY`. Create the PostgreSQL database and user before continuing.

### 4. Initialize the database

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The public catalog routes are `/en/catalog/` and `/fa/catalog/`. Wagtail Admin is available at `/admin/`.

## Environment variables

See [`.env.example`](.env.example) for the full list. Important settings include:

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django secret key; use a unique secret outside local development |
| `DJANGO_DEBUG` | Enables/disables debug mode |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hostnames |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated trusted origins, including scheme |
| `POSTGRES_DB` / `POSTGRES_USER` / `POSTGRES_PASSWORD` | PostgreSQL credentials |
| `POSTGRES_HOST` / `POSTGRES_PORT` | PostgreSQL connection endpoint |
| `WAGTAILADMIN_BASE_URL` | Public base URL used by Wagtail |

**Never commit `.env` or put production credentials in an issue, commit, or release archive.** If a real secret has been shared, rotate it; deleting the file from a later archive does not invalidate the old secret.

## Tests and checks

Run the test suite with the project's test settings (SQLite):

```bash
DJANGO_SETTINGS_MODULE=config.settings.test python manage.py test
```

On Windows PowerShell:

```powershell
$env:DJANGO_SETTINGS_MODULE = "config.settings.test"
python manage.py test
```

Run Django's deployment checks with production environment variables configured:

```bash
python manage.py check --deploy --settings=config.settings.production
```

Run the translation audit:

```bash
python scripts/i18n_audit.py .
```

After changing translatable strings, update and compile the catalogs:

```bash
python manage.py makemessages -l en -l fa
python manage.py compilemessages
```

## Docker

Build the image:

```bash
docker build -t optics-website .
```

Run it with production environment variables:

```bash
docker run --env-file .env -p 8000:8000 optics-website
```

The container uses `config.settings.production`. By default, its entrypoint runs migrations and collects static files before starting Gunicorn. For deployments that run these as separate release steps, set `RUN_MIGRATIONS=false` and/or `RUN_COLLECTSTATIC=false` on the application container. Run the corresponding management commands once as part of the deployment process.

If TLS terminates at a reverse proxy, configure the proxy to overwrite `X-Forwarded-Proto` and set `DJANGO_USE_X_FORWARDED_PROTO=true`. Do not enable this setting unless the application is reachable only through that trusted proxy. HSTS subdomain coverage is disabled by default; enable it only after confirming every subdomain supports HTTPS.

## Project status

Implemented areas include the bilingual site foundation, catalog, product specifications and images, Wagtail-managed pages, search, homepage, SEO, responsive styling, and Docker deployment configuration. Some registered applications and planned workflows (including a full quote-request workflow, news, newsletter, and partnerships features) remain placeholders or future work. See [`roadmap/`](roadmap/README.md) for the detailed plan and [`CHANGELOG.md`](CHANGELOG.md) for implementation history.

## Security notes

- Keep `.env` out of version control and release archives.
- Rotate any credentials that have ever been exposed.
- Use HTTPS in production and configure trusted proxy headers carefully.
- Run migrations as a single deployment step when deploying multiple application replicas.
- Persist uploaded media outside ephemeral containers.

## License

No license file is currently included. Add a `LICENSE` file before distributing or accepting external contributions under an open-source license.
