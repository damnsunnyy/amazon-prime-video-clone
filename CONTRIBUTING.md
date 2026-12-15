# Contributing

Prime Video Clone is a Django learning project. Keep changes focused on content browsing, user accounts, watchlists, ratings, and playback permissions.

## Local checks

```bash
python -m pip install -r requirements.txt
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
python manage.py collectstatic --noinput
```

## Engineering guidelines

- Require login for playback and user-specific watch history.
- Keep watchlist and rating uniqueness enforced at the database layer.
- Validate uploaded media types and size limits.
- Do not commit `.env`, SQLite databases, uploaded media, or user records.
- Keep production `DEBUG=False`, use a unique Django secret key, and configure allowed hosts.

## Pull requests

Describe the affected routes, models, migrations, permissions, and tests performed.
