"""
Подключение к базе данных и базовый класс моделей.

Поддерживает SQLite (локально) и PostgreSQL (хостинг) через DATABASE_URL.
"""
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings


# Для SQLite нужны дополнительные аргументы, чтобы корректно работали
# потоки и внешние ключи.
connect_args = {}
if settings.is_sqlite:
    connect_args = {"check_same_thread": False}

engine = create_engine(
    settings.database_url,
    connect_args=connect_args,
    echo=settings.debug,
)

# Фабрика сессий для работы с БД
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Базовый класс для всех ORM-моделей проекта."""
    pass


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI-зависимость: открывает сессию БД на время запроса
    и гарантированно закрывает её после.

    Использование в роутере:
        @app.get("/")
        def index(db: Session = Depends(get_db)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
