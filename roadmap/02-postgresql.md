# Phase 02 — PostgreSQL

## Goal
Replace SQLite with PostgreSQL for development and production consistency.

## Inspiration
No direct visual inspiration. This is infrastructure.

## Tasks
- [ ] Install PostgreSQL on Windows 11.
- [ ] Create database.
- [ ] Create dedicated development database user.
- [ ] Store credentials in `.env`.
- [ ] Configure Django PostgreSQL backend.
- [ ] Run migrations.
- [ ] Create superuser.
- [ ] Verify Wagtail admin.
- [ ] Test create/update/delete through ORM.
- [ ] Add indexes where justified.
- [ ] Document database setup.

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
