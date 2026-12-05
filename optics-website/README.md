# Optics Website — Technical Documentation

A bilingual (English/Persian) product-catalog and company website for an optics and photonics business, built with **Django**, **Wagtail**, and **PostgreSQL**.

The project supports RTL Persian pages, an editor-managed content system, and a technical product catalog.

> **Project status:** This is an unfinished demo project and is not production-ready. Some features are incomplete, experimental, or planned for future development.

This is a catalog and company website, not an e-commerce checkout platform. The current quotation CTA uses email; a full quotation workflow is not implemented.

## Highlights

- **Bilingual UI:** English (`en`) and Persian (`fa`), including RTL layout and localized URLs.
- **Product catalog:** Categories, subcategories, SKUs, product images, and typed technical specifications.
- **Content management:** Wagtail pages, reusable StreamField blocks, and editable site navigation/settings.
- **Search:** Localized product and page search with pagination.
- **SEO:** Localized metadata, canonical and `hreflang` links, Open Graph tags, JSON-LD, sitemap, and robots.txt.
- **Responsive UI:** Mobile, tablet, and desktop layouts, with light/dark themes and accessibility considerations.
- **Deployment foundation:** PostgreSQL configuration and a Docker/Gunicorn production image.

## Tech stack

| Layer | Technology |
|---|---|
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

### Requirements

- Python 3.14
- PostgreSQL
- `pip` and `venv`

Python 3.14 matches the project's Docker runtime.

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Copy `.env.example` to `.env`.

**Linux / macOS**

```bash
cp .env.example .env
```

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

Update the database settings and set a unique `DJANGO_SECRET_KEY`.

Create the PostgreSQL database and user before continuing.

### 3. Initialize the database

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 4. Run the development server

```bash
python manage.py runserver
```

Open the website at:

http://127.0.0.1:8000/

Public catalog routes:

- English: `/en/catalog/`
- Persian: `/fa/catalog/`

Wagtail Admin:

- `/admin/`

## Environment variables

See [`.env.example`](.env.example) for the full list.

| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | Django secret key |
| `DJANGO_DEBUG` | Enables or disables debug mode |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hostnames |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated trusted origins, including scheme |
| `POSTGRES_DB` | PostgreSQL database name |
| `POSTGRES_USER` | PostgreSQL username |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_HOST` | PostgreSQL connection host |
| `POSTGRES_PORT` | PostgreSQL connection port |
| `WAGTAILADMIN_BASE_URL` | Public base URL used by Wagtail |

**Never commit `.env` or include production credentials in issues, commits, or release archives.**

If a real secret has been exposed, rotate it. Removing the file from a later commit or archive does not invalidate the original secret.

## Tests and checks

### Run the test suite

The project uses SQLite through its test settings.

**Linux / macOS**

```bash
DJANGO_SETTINGS_MODULE=config.settings.test python manage.py test
```

**Windows PowerShell**

```powershell
$env:DJANGO_SETTINGS_MODULE = "config.settings.test"
python manage.py test
```

### Run Django deployment checks

Configure the production environment variables, then run:

```bash
python manage.py check --deploy --settings=config.settings.production
```

### Run the translation audit

```bash
python scripts/i18n_audit.py .
```

### Update translation catalogs

After changing translatable strings:

```bash
python manage.py makemessages -l en -l fa
python manage.py compilemessages
```

## Docker

### Build the image

```bash
docker build -t optics-website .
```

### Run the container

```bash
docker run --env-file .env -p 8000:8000 optics-website
```

The container uses `config.settings.production`.

By default, its entrypoint runs migrations and collects static files before starting Gunicorn.

For deployments that run these as separate release steps, set:

```env
RUN_MIGRATIONS=false
RUN_COLLECTSTATIC=false
```

Run the corresponding management commands once as part of the deployment process.

### Reverse proxy and HTTPS

If TLS terminates at a reverse proxy:

- Configure the proxy to overwrite `X-Forwarded-Proto`.
- Set `DJANGO_USE_X_FORWARDED_PROTO=true`.
- Ensure the application is reachable only through that trusted proxy.

Do not enable this setting unless the application is behind a trusted proxy.

HSTS subdomain coverage is disabled by default. Enable it only after confirming every subdomain supports HTTPS.

## Project status

This project is a **work-in-progress demo**, not a completed commercial product.

Implemented areas include:

- Bilingual website foundation
- Product catalog
- Product specifications and images
- Wagtail-managed pages
- Search
- Homepage
- SEO features
- Responsive styling
- Docker deployment configuration

Some registered applications and planned workflows—including a full quote-request workflow, news, newsletter, and partnerships features—remain placeholders or future work.

The project roadmap was developed with the assistance of AI to help organize development phases, planned features, and implementation tasks. AI tools were also used during development and implementation.

See the [PROJECT ROADMAP](roadmap/README.md) for planned features and development progress, and the [CHANGELOG](CHANGELOG.md) for implementation history.

## Security notes

- Keep `.env` out of version control and release archives.
- Rotate any credentials that have ever been exposed.
- Use HTTPS in production.
- Configure trusted proxy headers carefully.
- Run migrations as a single deployment step when deploying multiple application replicas.
- Persist uploaded media outside ephemeral containers.
- Review production settings before deployment.
- Do not assume demo features or workflows are production-ready.

## License

This project is licensed under the **MIT License**.

See the [`LICENSE`](https://github.com/RezaTaheri01/optics-website/blob/main/LICENSE) file for the full license text.
