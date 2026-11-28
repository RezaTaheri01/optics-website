# Phase 01 — Project Architecture

## Goal
Turn the working vanilla Wagtail project into a maintainable application structure.

## Inspiration
- **Thorlabs:** disciplined catalog architecture and predictable navigation.
- **phy-labs:** clean industrial/scientific presentation.
- **Veerayco:** simple corporate content separation.

Do not copy visual design yet. This phase is engineering architecture.

## Target structure
```text
optics-website/
├── config/
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   └── urls.py
├── apps/
│   ├── pages/
│   ├── catalog/
│   ├── quotes/
│   ├── partnerships/
│   └── site_settings/
├── templates/
├── static/
├── media/
├── locale/
├── .env
├── .env.example
├── .gitignore
├── manage.py
└── requirements.txt
```

## Tasks
- [x] Create application directories/apps.
- [x] Split settings into base/development/production.
- [x] Add environment-variable configuration.
- [x] Configure `SECRET_KEY`.
- [x] Configure `DEBUG`.
- [x] Configure `ALLOWED_HOSTS`.
- [x] Configure timezone.
- [x] Configure static/media paths.
- [x] Configure templates.
- [x] Configure Wagtail admin URLs.
- [x] Preserve the working Wagtail home/admin.
- [x] Add `.env.example` without secrets.
- [x] Verify `python manage.py check`.
- [x] Verify migrations.
- [x] Verify admin.
- [x] Verify frontend.

## Architecture rules
1. Do not create one Django app per model.
2. Keep catalog models together in `catalog`.
3. Keep quotation workflow together in `quotes`.
4. Keep reusable marketing pages in `pages`.
5. Keep global configuration in `site_settings`.
6. Avoid business logic inside templates.

## Acceptance criteria
- Project starts successfully.
- Admin works.
- Settings are environment-aware.
- Development and production configuration are separated.
- No secret is committed.

## Commit
`chore: configure project architecture`
