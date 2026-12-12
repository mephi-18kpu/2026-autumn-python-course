from .data_description import ImuData
from pathlib import Path

class ImuDecoder:

    @property
    def data_len(self) -> int:
        ...

    def clear(self) -> None:
        ...

    def save_recieved_data(self, filename: Path):
        ...

    def byte_processing(selfself, bt: bytes) -> None:
        ...

    @staticmethod
    def _bytes_to_imu_data(byte_list: list[bytes]) -> ImuData:
        ...
