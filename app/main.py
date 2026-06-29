"""
Точка входа в приложение «Монитор подписок».

Запуск:
    python -m app.main

После запуска:
    http://localhost:8000          — главная страница (заглушка)
    http://localhost:8000/health   — проверка состояния
    http://localhost:8000/docs     — Swagger API документация
"""
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app import crud
from app.config import BASE_DIR, settings
from app.database import Base, SessionLocal, engine
from app import models  # noqa: F401
from app.routers import categories, subscriptions


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Жизненный цикл приложения.

    При старте: создаёт таблицы в БД, если их ещё нет.
    Это упрощает запуск без ручных миграций.
    В продакшене рекомендуется использовать Alembic (см. Стоун 3).
    """
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        crud.seed_default_categories(db)
    yield


# Создание приложения FastAPI
app = FastAPI(
    title="Монитор подписок",
    description="Локальное приложение для учёта и аналитики подписок",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.include_router(categories.router)
app.include_router(subscriptions.router)

# Подключение статики (CSS, JS, изображения)
app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static",
)

# Подключение Jinja2-шаблонов
templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    """
    Главная страница — пока заглушка.

    Полноценный дашборд будет реализован в Стоуне 5.
    """
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Монитор подписок</title>
        <style>
            body {
                font-family: 'Segoe UI', Arial, sans-serif;
                background: linear-gradient(135deg, #9C3FFF, #FF1B8D);
                color: white;
                display: flex;
                align-items: center;
                justify-content: center;
                min-height: 100vh;
                margin: 0;
            }
            .card {
                background: rgba(255,255,255,0.15);
                backdrop-filter: blur(10px);
                padding: 50px;
                border-radius: 20px;
                text-align: center;
            }
            h1 { font-size: 2.5rem; margin-bottom: 10px; }
            p { font-size: 1.1rem; opacity: 0.9; }
            .status {
                margin-top: 20px;
                padding: 10px 20px;
                background: rgba(255,255,255,0.2);
                border-radius: 10px;
                display: inline-block;
            }
            a { color: #fff; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🧾 Монитор подписок</h1>
            <p>Скелет проекта успешно запущен!</p>
            <div class="status">
                Стоун 2 завершён. Основной интерфейс появится в Стоуне 5.
            </div>
            <p style="margin-top: 20px;">
                <a href="/docs">📋 API документация (Swagger)</a>
            </p>
        </div>
    </body>
    </html>
    """


@app.get("/health")
def health() -> dict[str, str]:
    """Проверка состояния приложения (для мониторинга/хостинга)."""
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )
