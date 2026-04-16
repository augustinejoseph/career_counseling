# Setup and environment

## Requirements

- Python 3.10+ (project uses 3.13 in dev)
- Dependencies: see `requirements.txt` (Django 5.x, DRF, SimpleJWT, `psycopg2-binary`, `python-dotenv`, `django-cors-headers`, `phonenumbers`)

## First-time run

```bash
cd /path/to/academics_counceling
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # edit SECRET_KEY and any DB vars
python manage.py migrate
python manage.py createsuperuser   # staff admin for JWT + Django admin
```

## Database

**Default:** **SQLite** at `db.sqlite3` (no Postgres required for local dev).

**PostgreSQL:** set `USE_POSTGRES=true` and `DB_NAME`, `DB_USER`, `DB_PASSWORD`, optional `DB_HOST` / `DB_PORT` (see `config/settings.py`).

> Note: `.env.example` may still mention `USE_SQLITE`; the code path in `settings.py` uses **`USE_POSTGRES`**. Prefer aligning `.env` with `settings.py`.

## Important environment variables

| Variable | Purpose |
|----------|---------|
| `SECRET_KEY` | Django secret |
| `DEBUG` | Default true in dev |
| `ALLOWED_HOSTS` | Comma-separated; default includes `testserver` for DRF `APIClient` |
| `USE_POSTGRES` | `true` → PostgreSQL block |
| `DB_*` | Postgres connection when enabled |
| `CORS_ALLOWED_ORIGINS` | Comma list, or `*` (dev only) |
| `REQUIRE_SESSION_TOKEN` | `true`/`false` — public submit/result token enforcement |
| `THROTTLE_ANON`, `THROTTLE_USER` | Override DRF throttle rates |
| `JWT_ACCESS_MINUTES`, `JWT_REFRESH_DAYS` | SimpleJWT lifetimes |

## Loading questionnaire content

1. **Full 40-question career set** (primary content module):

   ```bash
   python manage.py load_career_questionnaire
   ```

   - First run on an **empty** question table loads all rows.
   - **`--replace`**: deletes **all** questions/options then reloads — **blocked** if any `Response` exists (protects submissions).

2. **Small demo seed** (optional):

   ```bash
   python manage.py seed_demo_questions
   ```

   Skips if any `Question` already exists.

## Useful files

- `sample_api_requests.http` — example HTTP calls (adjust host/tokens).
- `manage.py` — sets `DJANGO_SETTINGS_MODULE=config.settings`.
