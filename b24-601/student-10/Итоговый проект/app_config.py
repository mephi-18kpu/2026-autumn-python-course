"""Загрузка настроек приложения из JSON."""

# System imports
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Self

# External imports

# User imports

#############################################


@dataclass
class AppConfig:
    """Настройки источника, ограничения чтения и пути к результатам."""

    source: str = "file"
    log_path: str = "example_file.log"
    port: str = "COM3"
    baudrate: int = 460800
    timeout: float = 2.0
    max_packets: int = 50
    output_dir: str = "results"

    def __post_init__(self) -> None:
        """Проверяет значения, переданные в конструктор.

        Raises:
            ValueError: Если значение параметра недопустимо.
        """
        if self.source not in ("file", "com"):
            raise ValueError('Параметр source должен быть "file" или "com".')
        for field in ("log_path", "port", "output_dir"):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Параметр {field} должен быть непустой строкой.")
        for field in ("baudrate", "max_packets"):
            value = getattr(self, field)
            if type(value) is not int or value <= 0:
                raise ValueError(f"Параметр {field} должен быть целым числом больше нуля.")
        if type(self.timeout) not in (int, float) or not 0 < self.timeout < float("inf"):
            raise ValueError("Параметр timeout должен быть конечным числом больше нуля.")

    @classmethod
    def load(cls, path: Path) -> Self:
        """Загружает параметры из файла или использует значения по умолчанию.

        Args:
            path: Путь к JSON-файлу.

        Returns:
            Проверенные настройки приложения.

        Raises:
            ValueError: Если настройки записаны в неверном формате.
            OSError: Если существующий файл не удалось прочитать.
        """
        try:
            with path.open("r", encoding="utf-8") as file:
                values = json.load(file)
        except FileNotFoundError:
            return cls()
        except json.JSONDecodeError as error:
            raise ValueError(f"Некорректный JSON в {path.name}: {error}") from error

        if not isinstance(values, dict):
            raise ValueError("В файле настроек должен быть JSON-объект.")

        try:
            return cls(**values)
        except TypeError as error:
            raise ValueError(f"Неизвестный параметр в {path.name}: {error}") from error
