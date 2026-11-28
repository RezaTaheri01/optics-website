# Phase 23 — Security

## Goal
Prepare the application for production safely.

## Inspiration
No website inspiration. Security follows Django/Wagtail best practices.

## Tasks
- [ ] `DEBUG=False` in production.
- [ ] Secret key from environment.
- [ ] `ALLOWED_HOSTS`.
- [ ] CSRF settings.
- [ ] Secure cookies.
- [ ] HTTPS.
- [ ] HSTS.
- [ ] Security headers.
- [ ] File upload validation.
- [ ] Document restrictions.
- [ ] Spam protection.
- [ ] Admin protection.
- [ ] User permissions.
- [ ] Dependency updates.
- [ ] Run `python manage.py check --deploy`.

## Acceptance criteria
Deployment passes Django security checks and no secrets are committed.

## Commit
`security: harden production configuration`
