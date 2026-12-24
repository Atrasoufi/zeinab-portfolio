# Portfolio API (Django + DRF)

## Local setup

Use the existing virtual environment; no additional packages are needed:

```sh
cd backend
SECRET_KEY=dev-only-change-me DEBUG=true .venv/bin/python manage.py migrate
SECRET_KEY=dev-only-change-me DEBUG=true .venv/bin/python manage.py runserver
```

Django does not load `.env` files automatically. Export variables in your shell,
prefix commands as above, or load them with your own environment tooling. The
development-only generated secret fallback is enabled only with `DEBUG=true`.
When `DEBUG` is false, set a strong `SECRET_KEY` or Django raises
`ImproperlyConfigured`.

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `DEBUG` | `false` | Enable Django debug mode (`true`, `1`, or `yes`). |
| `SECRET_KEY` | Generated only in debug mode | Required for non-debug deployments; use a unique secret. |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated allowed hostnames. |
| `CORS_ALLOWED_ORIGINS` | `http://localhost:3000,http://127.0.0.1:3000` | Comma-separated frontend origins. Vite's configured dev port is 3000. |
| `CONTACT_THROTTLE_RATE` | `5/hour` | DRF scoped contact request limit; accepts DRF rate formats such as `10/hour`. |

## API endpoints

All API routes are under `/api/v1/`.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/v1/health/` | Health status. |
| GET | `/api/v1/profile/` | First profile record, or `{}` if none exists. |
| GET | `/api/v1/skills/` | Skill list. |
| GET | `/api/v1/projects/` | Project list. |
| POST | `/api/v1/contact/` | Submit `sender_name`, `sender_email`, and `message`; response does not expose submitted content. Limited by `CONTACT_THROTTLE_RATE`. |

## Checks and tests

Run from `backend/`. Explicit environment values keep checks and tests reliable
and avoid depending on `.env` loading:

```sh
SECRET_KEY=test-only DEBUG=true .venv/bin/python manage.py check
SECRET_KEY=test-only DEBUG=true .venv/bin/python manage.py makemigrations --check --dry-run
SECRET_KEY=test-only DEBUG=true .venv/bin/python manage.py migrate
SECRET_KEY=test-only DEBUG=true .venv/bin/python manage.py test -v 2
```

## Deployment checklist

- Set a strong, private `SECRET_KEY` and `DEBUG=false`.
- Set `ALLOWED_HOSTS` to the deployed API hostnames.
- Set `CORS_ALLOWED_ORIGINS` to the exact production frontend origins.
- Choose an appropriate `CONTACT_THROTTLE_RATE` for the deployment.
- Run migrations and `manage.py check --deploy` against production settings.
- Configure a production-grade database, HTTPS, backups, and secret storage;
  the included SQLite configuration is intended for local development.
