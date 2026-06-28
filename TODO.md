# TODO.md — Чеклист проекта «Монитор подписок»

> Каждый пункт = один мини-стоун = один git commit.
> Работаем строго по порядку. Не переходим к следующему, пока текущий не завершён.

---

## ✅ Стоун 1: Документация
_Commit: `docs: initialize project documentation`_

- [x] Создать `AGENT.md` — спецификация проекта
- [x] Создать `TODO.md` — чеклист задач
- [x] Создать `README.md` — описание и инструкция по запуску

---

## ⏳ Стоун 2: Скелет проекта
_Commit: `chore: setup project skeleton and dependencies`_

- [ ] Создать `.gitignore` (Python, SQLite, .env, __pycache__, IDE)
- [ ] Создать `.env.example` с шаблоном переменных окружения
- [ ] Создать `requirements.txt` со всеми зависимостями
- [ ] Создать `app/__init__.py`
- [ ] Создать `app/config.py` — настройки через pydantic-settings
- [ ] Создать `app/database.py` — SQLAlchemy engine + session
- [ ] Создать `app/main.py` — FastAPI приложение + запуск uvicorn
- [ ] Проверить: `python -m app.main` запускается, открывается Swagger UI

---

## ⏳ Стоун 3: Модели БД + Миграции
_Commit: `feat: add database models and migrations`_

- [ ] Создать `app/models.py` — модели Category и Subscription
- [ ] Создать `app/schemas.py` — Pydantic-схемы для Category и Subscription
- [ ] Инициализировать Alembic: `alembic init alembic`
- [ ] Настроить Alembic на использование моделей из `app.models`
- [ ] Создать первую миграцию: `alembic revision --autogenerate -m "initial"`
- [ ] Проверить: миграция применяется, таблицы создаются в SQLite

---

## ⏳ Стоун 4: REST API — CRUD подписок и категорий
_Commit: `feat: implement subscriptions CRUD API`_

- [ ] Создать `app/crud.py` — CRUD-операции для Category и Subscription
- [ ] Создать `app/routers/__init__.py`
- [ ] Создать `app/routers/categories.py` — эндпоинты GET (список), POST, PUT, DELETE
- [ ] Создать `app/routers/subscriptions.py` — эндпоинты GET, POST, PUT, DELETE + поиск и фильтрация
- [ ] Подключить роутеры в `app/main.py`
- [ ] Добавить сидирование предустановленных категорий при запуске
- [ ] Проверить через Swagger UI: все CRUD-операции работают

---

## ⏳ Стоун 5: Фронтенд — базовый UI
_Commit: `feat: create frontend templates and layout`_

- [ ] Создать `app/templates/base.html` — базовый layout с TailwindCSS + Alpine.js + HTMX
- [ ] Создать `app/templates/components/header.html` — навигация
- [ ] Создать `app/templates/components/subscription_card.html` — карточка подписки
- [ ] Создать `app/templates/components/empty_state.html` — пустое состояние
- [ ] Создать `app/templates/index.html` — главная: дашборд + список подписок + HTMX-поиск
- [ ] Создать `app/templates/subscription_form.html` — форма создания/редактирования
- [ ] Создать `static/css/style.css` — кастомные стили
- [ ] Создать `static/js/app.js` — Alpine.js и HTMX логика
- [ ] Настроить раздачу статики в `app/main.py`
- [ ] Проверить: полный цикл CRUD через браузер

---

## ⏳ Стоун 6: Аналитика расходов
_Commit: `feat: add analytics dashboard`_

- [ ] Создать `app/routers/analytics.py` — API аналитики:
  - [ ] Расходы по категориям (для pie chart)
  - [ ] Расходы по месяцам (для bar chart)
  - [ ] Сводная статистика (самая дорогая, дешёвая, средняя)
- [ ] Реализовать логику расчётов в `app/crud.py`
- [ ] Создать `app/templates/analytics.html` — страница аналитики
- [ ] Создать `static/js/charts.js` — инициализация Chart.js графиков
- [ ] Добавить ссылку в навигацию
- [ ] Проверить: графики отображаются корректно

---

## ⏳ Стоун 7: Прогноз платежей
_Commit: `feat: implement payment forecast`_

- [ ] Создать `app/routers/forecast.py` — API прогноза:
  - [ ] Расходы на неделю / месяц / год
  - [ ] Список предстоящих платежей (для календаря)
  - [ ] Данные для линейного графика (12 месяцев)
- [ ] Реализовать логику прогнозирования в `app/crud.py`
- [ ] Создать `app/templates/forecast.html` — страница прогноза
- [ ] Добавить графики и календарь платежей
- [ ] Добавить ссылку в навигацию
- [ ] Проверить: прогноз рассчитывается корректно

---

## ⏳ Стоун 8: Фоновый планировщик
_Commit: `feat: add background scheduler for notifications`_

- [ ] Создать `app/scheduler.py` — APScheduler:
  - [ ] Проверка предстоящих платежей (1 день, 3 дня до списания)
  - [ ] Логирование уведомлений в консоль
- [ ] Интегрировать планировщик в `app/main.py` (запуск при старте)
- [ ] Добавить статус «напоминание отправлено» в модель Subscription
- [ ] Проверить: планировщик работает, уведомления выводятся в лог

---

## ⏳ Стоун 9: Тесты
_Commit: `test: add unit and integration tests`_

- [ ] Создать `tests/__init__.py`
- [ ] Создать `tests/conftest.py` — фикстуры (TestClient, тестовая БД, тестовые данные)
- [ ] Создать `tests/test_api.py` — интеграционные тесты всех API эндпоинтов
- [ ] Создать `tests/test_crud.py` — unit-тесты CRUD-операций
- [ ] Создать `tests/test_analytics.py` — тесты расчётов аналитики и прогноза
- [ ] Проверить: `pytest` проходит без ошибок, все тесты зеленые

---

## ⏳ Стоун 10: Финализация
_Commit: `docs: update README with final instructions`_

- [ ] Полировать UI/UX: единый стиль, адаптивность, обработка ошибок
- [ ] Обновить `README.md` скриншотами и финальной инструкцией
- [ ] Обновить `AGENT.md` — итоговый лог прогресса
- [ ] Обновить `TODO.md` — отметить все задачи завершёнными
- [ ] Финальная проверка: полный цикл от запуска до использования

---

## Итого: 10 стоунов, 10 коммитов
