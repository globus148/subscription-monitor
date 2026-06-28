"""
Настройки приложения.

Конфигурация загружается из переменных окружения или файла .env.
Используется pydantic-settings для типобезопасного доступа к настройкам.
"""
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# Корневая директория проекта (где лежат AGENT.md, requirements.txt и т.д.)
BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Настройки приложения, загружаемые из .env."""

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ----- База данных -----
    # SQLite по умолчанию (локально), можно переключить на PostgreSQL для хостинга
    database_url: str = "sqlite:///./subscriptions.db"

    # ----- Сервер -----
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True

    # ----- Email-парсер -----
    # Как часто (в минутах) планировщик проверяет почту
    email_check_interval_minutes: int = 5

    # За сколько дней до списания напоминать (строка "1,3" из .env)
    notify_days_before: str = "1,3"

    # Ключ шифрования паролей email-аккаунтов (Fernet).
    # Пустой — используется ключ по умолчанию (только для локальной разработки).
    email_encryption_key: str = ""

    @property
    def notify_days_list(self) -> list[int]:
        """Преобразует строку "1,3" в список [1, 3]."""
        if not self.notify_days_before.strip():
            return []
        return [int(d.strip()) for d in self.notify_days_before.split(",")]

    @property
    def is_sqlite(self) -> bool:
        """True, если используется SQLite (нужны специальные настройки пула)."""
        return self.database_url.startswith("sqlite")


# Единый экземпляр настроек для всего приложения
settings = Settings()
