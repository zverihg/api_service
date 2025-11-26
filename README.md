# QA Service

API-сервис для вопросов и ответов на Django + DRF.

## Запуск

1. Скопируйте `env.example` в `.env` и при необходимости измените значения.
2. Соберите и запустите сервис:
   ```bash
   docker-compose up --build
   ```
3. Приложение доступно на `http://localhost:8000`.

## Доступные эндпоинты

- `GET /questions/` — список вопросов.
- `POST /questions/` — создать вопрос.
- `GET /questions/{id}` — вопрос с ответами.
- `DELETE /questions/{id}` — удалить вопрос и ответы.
- `POST /questions/{id}/answers/` — добавить ответ.
- `GET /answers/{id}` — получить ответ.
- `DELETE /answers/{id}` — удалить ответ.

Все ответы и вопросы валидируются на непустой текст. Удаление вопроса каскадно удаляет ответы. Нельзя создать ответ для несуществующего вопроса.

## Разработка

```bash
python -m venv .venv
. .venv/bin/activate        # в PowerShell: .\.venv\Scripts\activate
pip install -r requirements.txt
python backend/manage.py migrate
python backend/manage.py runserver
```

Тесты:

```bash
pytest
```

## Стек

- Django 5 + DRF
- PostgreSQL
- pytest / pytest-django
- Docker & docker-compose


