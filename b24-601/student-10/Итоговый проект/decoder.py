"""Декодирование двоичных пакетов измерений «Гиронавта»."""

# System imports
from dataclasses import dataclass
from struct import Struct

# External imports

# User imports

#############################################

HEADER = bytes.fromhex("FB 01 FF 0C")
PAYLOAD = Struct("<I4x10f")
PACKET_SIZE = len(HEADER) + PAYLOAD.size + 1


@dataclass(frozen=True)
class TriaxialData:
    """Три компоненты измеряемой величины."""

    x: float
    y: float
    z: float


@dataclass(frozen=True)
class GyronavtData:
    """Поля одного пакета, прошедшего проверку CRC."""

    time_ticks: int
    acc: TriaxialData
    gyro: TriaxialData
    mag: TriaxialData
    bar: float


def _crc8(data: bytes) -> int:
    crc = 0xFF

    for byte in data:
        crc ^= byte
        for _ in range(8):
            high_bit = crc & 0x80
            crc = (crc << 1) & 0xFF
            if high_bit:
                crc ^= 0x31

    return crc


def _decode_payload(payload: bytes) -> GyronavtData:
    time_ticks, ax, ay, az, gx, gy, gz, mx, my, mz, bar = PAYLOAD.unpack(payload)

    return GyronavtData(
        time_ticks=time_ticks,
        acc=TriaxialData(ax, ay, az),
        gyro=TriaxialData(gx, gy, gz),
        mag=TriaxialData(mx, my, mz),
        bar=bar,
    )


class GyronavtDecoder:
    """Собирает пакеты из последовательности отдельных байтов."""

    def __init__(self) -> None:
        """Инициализирует пустой буфер приёма."""
        self._buffer: bytearray = bytearray()

    def feed_byte(self, byte: bytes) -> GyronavtData | None:
        """Добавляет байт и при завершении корректного пакета декодирует его.

        Args:
            byte: Объект bytes длиной ровно один байт.

        Returns:
            Измерение или None, если готового измерения пока нет.

        Raises:
            ValueError: Если передано другое число байтов.
        """
        if len(byte) != 1:
            raise ValueError("Декодер принимает ровно один байт.")

        self._buffer.extend(byte)
        start = self._buffer.find(HEADER)
        if start == -1:
            prefix_limit = len(HEADER) - 1
            del self._buffer[:-prefix_limit]
            return None

        del self._buffer[:start]
        if len(self._buffer) < PACKET_SIZE:
            return None

        packet = bytes(self._buffer[:PACKET_SIZE])
        if _crc8(packet[:-1]) != packet[-1]:
            del self._buffer[0]
            return None

        del self._buffer[:PACKET_SIZE]
        return _decode_payload(packet[len(HEADER):-1])
