"""Общий интерфейс источника байтов и чтение бинарного лога."""

# System imports
from abc import ABC, abstractmethod
from pathlib import Path
from types import TracebackType
from typing import BinaryIO, Self

# External imports

# User imports

#############################################


class BytesSource(ABC):
    """Источник байтов, время работы которого ограничено блоком with."""

    @abstractmethod
    def open(self) -> None:
        """Открывает ресурс для чтения."""

    @abstractmethod
    def read_byte(self) -> bytes:
        """Возвращает один байт или b'' при достижении конца потока."""

    @abstractmethod
    def close(self) -> None:
        """Закрывает ранее открытый ресурс."""

    def __enter__(self) -> Self:
        """Открывает ресурс и возвращает источник для блока with."""
        self.open()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Закрывает ресурс при выходе из блока with."""
        self.close()


class FileSource(BytesSource):
    """Источник байтов из двоичного файла с измерениями."""

    def __init__(self, path: Path) -> None:
        """Запоминает путь к логу для последующего открытия.

        Args:
            path: Путь к двоичному файлу.
        """
        self._path: Path = path
        self._file: BinaryIO | None = None

    def open(self) -> None:
        """Открывает лог в двоичном режиме."""
        self._file = self._path.open("rb")

    def read_byte(self) -> bytes:
        """Читает байт из открытого файла.

        Returns:
            Один байт или пустой объект bytes в конце файла.

        Raises:
            RuntimeError: Если источник не открыт.
        """
        if self._file is None:
            raise RuntimeError("Файловый источник не открыт.")
        return self._file.read(1)

    def close(self) -> None:
        """Закрывает файл, если он открыт."""
        if self._file is not None:
            self._file.close()
            self._file = None
