from enum import Enum
from typing import Callable
from pathlib import Path
from .data_description import ImuData, ImuDataIndexes
from .utils import bytes_to_uint32,bytes_to_float,bytes_to_triaxial

class Stage(Enum):
    WantHeader = 1
    WantFormat = 2
    WantLength = 3
    WantData = 4
    WantControlSum = 5


class ImuDecoder:
    _header = [b'\x7e', b'\xE7']            #b'..' это байтовая запись числа и ожидаемые заголовки 7e и E7
    _ImuDataFormatBt: bytes = b'\xC8'       #Если формат такой то мы принимаем ImuData
    def __init__(self):
        self._stage: Stage  = Stage.WantHeader

        self.received_data: list[ImuData] = []      #Получили пакет, совпала контрольная сумма - записали
        self._received_bytes:  list[bytes] = []
        self._decode_func: Callable[[list[bytes]], None] = self._bytes_to_imu_data

        self._fmt_to_decode_func: dict[bytes, Callable[[list[bytes]], None]] = {
            self._ImuDataFormatBt: self._bytes_to_imu_data
        }

        self._data_bt_index: int = 0    #Получая каждый байт будет увеличивать этот счетчик на единицу
        self._package_size:  int = 0

        self._num_correct_packages: int = 0
        self._num_wrong_packages: int = 0

    @property
    def data_len(self) -> int:
        return len(self.received_data)

    def clear(self) -> None:        #Просто все очищаем
        self.received_data: list[ImuData] = []
        self._received_bytes: list[bytes] = []

        self._data_bt_index = 0
        self._package_size = 0

        self._num_correct_packages = 0
        self._num_wrong_packages = 0

    def save_received_data(self, filename: Path):
        ...

    def byte_processing(self, bt: bytes) -> None:
        self._received_bytes.append(bt)

        match self._stage:
            case Stage.WantHeader:
                if self._received_bytes[-len(self._header):] == self._header:
                    self._stage = Stage.WantFormat
                    self._received_bytes = self._header.copy()
                    self._data_bt_index = 0     #Сбросили счетчик

            case Stage.WantFormat:
                try:
                    self._decode_func = self._fmt_to_decode_func[bt]
                    self._stage = Stage.WantLength
                except KeyError:
                    self._stage = Stage.WantHeader #сброс
                    self._num_wrong_packages += 1
                    print(f"Неизвестный формат пакета {bt}!")

            case Stage.WantLength:
                self._package_size = self._get_package_size(bt)
                self._stage = Stage.WantData
            case Stage.WantData:
                if self._data_bt_index < self._package_size -1:
                    self._data_bt_index += 1
                else:
                    self._stage = Stage.WantControlSum

            case Stage.WantControlSum:
                if bt == self._count_control_sum(self._received_bytes):
                    self._decode_func(self._received_bytes)
                    self._num_correct_packages += 1
                else:
                    self._num_wrong_packages += 1
                    print(f"Ошибка контрольной суммы пакета!")


                self._stage = Stage.WantHeader
                self._received_bytes = []
                self._data_bt_index = 0

    @staticmethod
    def _get_package_size(bt: bytes) -> int:
        return int.from_bytes(bt, 'big')

    @staticmethod
    def _count_control_sum(data_bytes: list[bytes]) -> bytes:
        total = 0
        for b in data_bytes[:-1]:
            total += int.from_bytes(b,'big')
        return bytes([total & 0xFF])    #Логическое умножение

    def _bytes_to_imu_data(self, byte_list: list[bytes]) -> None:
        time = bytes_to_uint32(byte_list[ImuDataIndexes.time_index : ImuDataIndexes.time_index + 4])
        package = ImuData(time, acc, gyro)
        self.received_data.append(package)
