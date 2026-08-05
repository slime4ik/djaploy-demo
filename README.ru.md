[English](./README.md) · **Русский**

# djaploy-demo

Минимальный Django-проект. Разворачиваешь как есть через [djaploy](https://djaploy.dev) и видишь,
как реально работает весь стек: HTTPS, статика, база с миграциями, админка. Форкни или задеплой
прямо из дашборда djaploy, без своего репозитория.

## Что доказывает

Главная показывает четыре живых значения. Каждое значит, что часть стека работает:

- **Посещения**: счётчик в SQLite. Растёт при обновлении страницы, значит миграции прошли и volume жив.
- **Время на сервере**: рендерит Django на каждый запрос, а не отдаётся статикой.
- **DEBUG**: `False` в проде, потому что djaploy сам его выставляет.
- **Контейнер**: hostname контейнера, где крутится gunicorn.

CSS страницы приходит из `/static/`, значит `collectstatic` и раздача статики тоже работают. Админка на `/admin/`.

## Деплой через djaploy

Наведи [djaploy](https://djaploy.dev) на этот репозиторий (или задеплой из дашборда вообще без своего
репо) и выбери стек **Django**. djaploy сам:

- соберёт образ и поднимет контейнер;
- прогонит `migrate` и `collectstatic` на каждом деплое;
- впишет `DOMAIN`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` и `DEBUG=False` в `.env`;
- выпустит и продлит HTTPS;
- создаст суперпользователя, если попросишь.

Пустого `.env` хватает.

## Запуск локально

Без Docker:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
# http://127.0.0.1:8000
```

С Docker. В compose стоит `expose` (это для Caddy-шлюза djaploy), поэтому добавь
`ports: ["8000:8000"]`, если хочешь достучаться с хоста:

```bash
cp .env.example .env
docker compose up --build
```

## Структура

```
config/              Django-проект (settings, urls, wsgi)
demo/                приложение: модель, вью, шаблон, статика, миграция
Dockerfile           только сборка: python 3.12-slim + requirements
docker-compose.yml   один сервис web на 8000, volumes под static/media/sqlite
entrypoint.sh        прогоняет migrate + collectstatic, потом gunicorn
requirements.txt     Django + gunicorn
.env.example         работает пустым, остальное допишет djaploy
```

## migrate / collectstatic

`entrypoint.sh` прогоняет `migrate` и `collectstatic`, чтобы проект работал где угодно. djaploy для
стека Django тоже гоняет их на каждом деплое, так что в своих проектах `command` в compose можно
оставлять голым gunicorn.

Исходники: [github.com/slime4ik/djaploy-demo](https://github.com/slime4ik/djaploy-demo) · [djaploy.dev](https://djaploy.dev)
