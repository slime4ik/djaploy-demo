# djaploy-demo

Минимальный Django-проект для теста [djaploy](https://djaploy.dev) — задеплой его
на свой сервер и посмотри, как работает сервис, не подключая свои репозитории.

Страница показывает счётчик посещений из базы, время сервера и hostname
контейнера. Есть админка на `/admin`.

## Деплой через djaploy

1. Войди на [djaploy.dev](https://djaploy.dev) через GitHub.
2. На дашборде под списком репозиториев есть карточка **djaploy-demo** — жми Deploy.
3. Укажи домен, IP сервера и пароль SSH. `.env` можно оставить пустым.
4. Через пару минут проект живёт на твоём домене по HTTPS.

Хочешь пощупать всё: в «Дополнительных настройках» включи суперпользователя
(появится доступ в `/admin`), Grafana и VPN.

## Локальный запуск

```bash
cp .env.example .env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Что внутри

- Django 5.2 + gunicorn, SQLite в volume
- `docker-compose.yml` с сервисом `web` на порту 8000 — ровно то, что ждёт djaploy
- `entrypoint.sh` при старте контейнера гоняет `migrate` и `collectstatic`
- работает с пустым `.env`: DOMAIN, ALLOWED_HOSTS, CSRF и DEBUG=False djaploy дописывает сам
