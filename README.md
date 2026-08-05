**English** · [Русский](./README.ru.md)

# djaploy-demo

A minimal Django project. Deploy it as-is with [djaploy](https://djaploy.dev) and watch the whole
stack actually run: HTTPS, static files, a database with migrations, the admin. Fork it, or deploy it
from the djaploy dashboard without a repo of your own.

## What it proves

The home page shows four live values. Each one means a piece of the stack works:

- **Visits**: a counter in SQLite. It grows on refresh, so migrations ran and the volume persists.
- **Server time**: rendered by Django on every request, not a static file.
- **DEBUG**: `False` in production, because djaploy sets it.
- **Container**: the hostname of the container running gunicorn.

The page's CSS comes from `/static/`, so `collectstatic` and static serving work too. Admin is at `/admin/`.

## Deploy with djaploy

Point [djaploy](https://djaploy.dev) at this repo (or deploy it from the dashboard with no repo of
your own) and pick the **Django** stack. djaploy will:

- build the image and start the container;
- run `migrate` and `collectstatic` on every deploy;
- write `DOMAIN`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` and `DEBUG=False` into `.env`;
- issue and renew HTTPS;
- create a superuser if you ask for one.

An empty `.env` is enough.

## Run it locally

Without Docker:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
# http://127.0.0.1:8000
```

With Docker. The compose file uses `expose` (that's for djaploy's Caddy gateway), so add
`ports: ["8000:8000"]` if you want to hit it from your host:

```bash
cp .env.example .env
docker compose up --build
```

## Layout

```
config/              Django project (settings, urls, wsgi)
demo/                the app: model, view, template, static, migration
Dockerfile           build only: python 3.12-slim + requirements
docker-compose.yml   one web service on 8000, volumes for static/media/sqlite
entrypoint.sh        runs migrate + collectstatic, then gunicorn
requirements.txt     Django + gunicorn
.env.example         works empty; djaploy fills in the rest
```

## migrate / collectstatic

`entrypoint.sh` runs `migrate` and `collectstatic`, so the project works anywhere. djaploy also runs
them for the Django stack on every deploy, so in your own projects the compose `command` can be just
gunicorn.

Source: [github.com/slime4ik/djaploy-demo](https://github.com/slime4ik/djaploy-demo) · [djaploy.dev](https://djaploy.dev)
