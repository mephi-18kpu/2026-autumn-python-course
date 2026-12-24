"""Чтение измерений из источника байтов."""

# System imports

# External imports

# User imports
from byte_source import BytesSource
from decoder import GyronavtData, GyronavtDecoder

#############################################


class Controller:
    """Управляет одним сеансом чтения и накапливает готовые измерения."""

    def __init__(
        self, source: BytesSource, decoder: GyronavtDecoder, max_packets: int
    ) -> None:
        """Сохраняет компоненты, нужные для чтения.

        Args:
            source: Источник байтов.
            decoder: Декодер для текущего сеанса.
            max_packets: Предельное число корректных пакетов.
        """
        self._source: BytesSource = source
        self._decoder: GyronavtDecoder = decoder
        self._max_packets: int = max_packets

    def run(self) -> list[GyronavtData]:
        """Открывает источник и читает данные до условия остановки.

        Returns:
            Список измерений в порядке получения.

        Raises:
            OSError: Если источник не удалось открыть, прочитать или закрыть.
        """
        measurements: list[GyronavtData] = []

        with self._source as source:
            while len(measurements) < self._max_packets:
                try:
                    byte = source.read_byte()
                except TimeoutError:
                    break

                if byte == b"":
                    break

                measurement = self._decoder.feed_byte(byte)
                if measurement is not None:
                    measurements.append(measurement)

        return measurements
