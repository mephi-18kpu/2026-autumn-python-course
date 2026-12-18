from collections.abc import Callable

from .data_description import  ImuData
from pathlib import Path
from enum import Enum
from typing import Callable

class Stage(Enum):
    WantHeader = 1
    WantFormat = 2
    WantLength = 3
    WantData = 4
    WantControlSum = 5

class ImuDecoder:
    _ImuDataFormat: bytes = b'\xC8'

class ImuDecoder:
    def __init__(self):
        self._stage: Stage = Stage.WantHeader
        self._header = [b'\x7E', b'\xE7']

        self.save_received_data: list[ImuData] = []
        self._received_bytes: list[bytes] = []
        self._decode_func: Callable[[list[bytes]], None] = self._bytes_to_imu_data


        self._data_bt_index: int = 0
        self._package_size: int = 0

        self._num_correct_packages: int = 0
        self._num_wrong_packages:int = 0


    @property
    def data_len(self) -> int:
        return len(self.save_received_data)


    def clear(self) -> None:
        self.save_received_data: list[ImuData] = []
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
            case Stage.WantFormat:
            if self._reseveies bytes[-len](self._header):] == self
            case Stage.WantData:
                ...
            case Stage.WantControlSum:
                ...
            case Stage.WantHeader:
                ...








    def _bytes_to_imu_data(self, byte_list: list[bytes]) -> None:
        ...

