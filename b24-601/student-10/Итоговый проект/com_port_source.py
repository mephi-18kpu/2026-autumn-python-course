"""Чтение байтов из последовательного порта."""

# System imports

# External imports
import serial

# User imports
from byte_source import BytesSource

#############################################


class ComPortSource(BytesSource):
    """Источник байтов из COM-порта с ограничением времени ожидания."""

    def __init__(self, port: str, baudrate: int, timeout: float) -> None:
        """Сохраняет параметры последовательного порта.

        Args:
            port: Имя порта в системе.
            baudrate: Скорость обмена в бодах.
            timeout: Время ожидания одного байта в секундах.
        """
        self._port: str = port
        self._baudrate: int = baudrate
        self._timeout: float = timeout
        self._connection: serial.Serial | None = None

    def open(self) -> None:
        """Открывает порт с выбранными параметрами."""
        self._connection = serial.Serial(
            port=self._port,
            baudrate=self._baudrate,
            timeout=self._timeout,
        )

    def read_byte(self) -> bytes:
        """Читает один байт из открытого порта.

        Returns:
            Полученный байт.

        Raises:
            RuntimeError: Если порт не открыт.
            TimeoutError: Если байт не поступил за заданное время.
            serial.SerialException: Если возникла ошибка чтения порта.
        """
        if self._connection is None:
            raise RuntimeError("COM-порт не открыт.")

        byte = self._connection.read(1)
        if not byte:
            raise TimeoutError(f"Истёк тайм-аут чтения из {self._port}.")
        return byte

    def close(self) -> None:
        """Закрывает порт, если он открыт."""
        if self._connection is not None:
            self._connection.close()
            self._connection = None
