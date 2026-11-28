# Phase 02 — PostgreSQL

## Goal
Replace SQLite with PostgreSQL for development and production consistency.

## Inspiration
No direct visual inspiration. This is infrastructure.

## Tasks
- [x] Install PostgreSQL on Windows 11.
- [x] Create database.
- [x] Create dedicated development database user.
- [x] Store credentials in `.env`.
- [x] Configure Django PostgreSQL backend.
- [x] Run migrations.
- [x] Create superuser.
- [x] Verify Wagtail admin.
- [x] Test create/update/delete through ORM.
- [x] Add indexes where justified.
- [x] Document database setup.

## Recommended environment variables
```text
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5432
```

## Acceptance criteria
- `python manage.py check` passes.
- `python manage.py migrate` passes.
- Wagtail uses PostgreSQL.
- No database password exists in Git.

## Commit
`chore: configure PostgreSQL`
