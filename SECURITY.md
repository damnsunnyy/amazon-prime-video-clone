# Security policy

## Reporting

Report vulnerabilities privately to **shubham.meghani.work@gmail.com**. Include affected views, reproduction steps, impact, and a mitigation. Do not include real passwords, session cookies, user records, or uploaded media.

## Deployment requirements

- Set a unique `DJANGO_SECRET_KEY` of at least 50 characters.
- Set `DEBUG=False` and an explicit `ALLOWED_HOSTS` list in production.
- Serve over HTTPS and keep secure session/CSRF cookies enabled.
- Never commit `.env`, database files, uploaded media, or production credentials.

## User data

Watchlists, ratings, viewing progress, and account data are private user records. Preserve authentication and ownership checks on all user-specific views.
