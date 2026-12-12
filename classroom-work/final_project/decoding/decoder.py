from pathlib import Path
from .data_description import ImuData

class ImuDecoder:

    @property
    def data_len(self) -> int:
        ...

    def clear(self) -> None:
        ...

    def save_received_data(self, filename: Path) -> None:
        ...

    def byte_processing(self, bt: bytes) -> None:
        ...

    @staticmethod
    def _bytes_to_imu_data(byte_list: list[bytes]) -> ImuData:
        ...