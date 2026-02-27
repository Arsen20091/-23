# Django News App

Веб-приложение для публикации новостей на Django с использованием SQLite и `uv`.

## Возможности

- Django admin для управления новостями (`Article`)
- Публичная главная страница со списком последних новостей
- Поиск по заголовку новости (`q` в query string)
- Детальная страница новости с полным текстом, автором и датой публикации
- Class-Based Views для публичной части
- Простая стилизация в `templates/base.html`

## Технологии

- Python
- Django
- SQLite
- uv (менеджер пакетов и окружения)

## Структура проекта

- `news_site/` - конфигурация Django-проекта
- `news/` - приложение новостей (модели, views, urls, admin)
- `templates/` - HTML-шаблоны
- `.env.example` - пример переменных окружения

## Быстрый старт

### 1. Установите uv

Официальная инструкция: <https://docs.astral.sh/uv/getting-started/installation/>

Пример для macOS/Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Если после установки команда `uv` не находится, используйте полный путь:

```bash
~/.local/bin/uv --version
```

### 2. Подготовьте окружение и зависимости

```bash
uv venv
source .venv/bin/activate
uv sync
```

### 3. Настройте переменные окружения

```bash
cp .env.example .env
```

Обязательный параметр для продакшена:

- `DJANGO_SECRET_KEY` - секретный ключ Django

Дополнительные параметры:

- `DJANGO_DEBUG` - `1` или `0`
- `DJANGO_ALLOWED_HOSTS` - список хостов через запятую
- `DJANGO_DB_PATH` - путь к SQLite БД (по умолчанию `db.sqlite3`)

### 4. Примените миграции

```bash
uv run python manage.py migrate
```

### 5. Создайте администратора

```bash
uv run python manage.py createsuperuser
```

### 6. Запустите проект

```bash
uv run python manage.py runserver
```

После запуска:

- Главная страница: <http://127.0.0.1:8000/>
- Админка: <http://127.0.0.1:8000/admin/>

## Использование фильтрации

На главной странице доступен поиск по заголовку. Можно использовать напрямую:

```text
http://127.0.0.1:8000/?q=ключевое+слово
```

## Модель данных

`Article`:

- `title` (`CharField`) - заголовок
- `content` (`TextField`) - содержимое
- `author` (`ForeignKey -> User`) - автор
- `created_at` (`DateTimeField`, `auto_now_add=True`) - дата создания
- `updated_at` (`DateTimeField`, `auto_now=True`) - дата обновления
- `is_published` (`BooleanField`) - статус публикации

## Тесты

```bash
uv run python manage.py test
```
