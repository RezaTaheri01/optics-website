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
- [ ] Create application directories/apps.
- [ ] Split settings into base/development/production.
- [ ] Add environment-variable configuration.
- [ ] Configure `SECRET_KEY`.
- [ ] Configure `DEBUG`.
- [ ] Configure `ALLOWED_HOSTS`.
- [ ] Configure timezone.
- [ ] Configure static/media paths.
- [ ] Configure templates.
- [ ] Configure Wagtail admin URLs.
- [ ] Preserve the working Wagtail home/admin.
- [ ] Add `.env.example` without secrets.
- [ ] Verify `python manage.py check`.
- [ ] Verify migrations.
- [ ] Verify admin.
- [ ] Verify frontend.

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
