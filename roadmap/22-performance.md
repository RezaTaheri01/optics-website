# Phase 22 — Performance

## Goal
Deliver a fast catalog without unnecessary infrastructure.

## Inspiration
- **Thorlabs:** large catalog sites demonstrate the value of efficient information architecture.
- **phy-labs:** keep the visual experience fast and focused.

## Tasks
- [ ] Database indexes.
- [ ] `select_related()`.
- [ ] `prefetch_related()`.
- [ ] Avoid N+1 queries.
- [ ] Wagtail image renditions.
- [ ] Responsive images.
- [ ] Lazy loading.
- [ ] Static asset compression.
- [ ] Browser caching.
- [ ] Template caching where justified.
- [ ] PostgreSQL query inspection.
- [ ] Lighthouse testing.

## Rule
Do not add Redis/Celery/Elasticsearch without a real requirement.

## Acceptance criteria
Core pages load efficiently and database queries are reasonable.

## Commit
`perf: optimize site performance`
