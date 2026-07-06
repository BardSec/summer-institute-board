# Summer Institute — Message Board

A minimal open message board for the **Summer Institute** conference. Anyone can post a
message and read what others have shared — no login required.

Built with Flask + PostgreSQL + SQLAlchemy, containerized with Docker Compose.

## Features

- Open posting (optional name, defaults to "Anonymous")
- Newest-first message feed
- CSRF-protected form submissions
- Configurable event name via `EVENT_NAME`
- `/healthz` endpoint for container health checks

## Quick start

```bash
cp .env.example .env      # optional — sensible defaults are baked in
docker compose up --build
```

Then open http://localhost:8080

## Project structure

```
app/
  __init__.py     # create_app() application factory
  extensions.py   # SQLAlchemy instance
  models.py       # Message model
  services.py     # Business logic (validation, persistence)
  routes.py       # Thin route handlers (blueprint)
  templates/
    index.html    # Bootstrap 5 board UI
wsgi.py           # Gunicorn / dev entry point
Dockerfile
docker-compose.yml
```

## Environment variables

| Variable       | Purpose                                        | Default                |
|----------------|------------------------------------------------|------------------------|
| `SECRET_KEY`   | Flask session/CSRF signing key                 | `dev-only-change-me`   |
| `EVENT_NAME`   | Conference name shown in the UI                | `Summer Institute`     |
| `DATABASE_URL` | SQLAlchemy connection string (set by compose)  | —                      |

## Notes

- Tables are created automatically on first boot via `db.create_all()`. This is a
  deliberate simplification for a single-table throwaway board — if this grows into
  something longer-lived, switch to Alembic migrations per the standard archetype.
- The board is intentionally **unauthenticated**. Don't expose it publicly without a
  reverse proxy / basic gating if spam is a concern.
```
