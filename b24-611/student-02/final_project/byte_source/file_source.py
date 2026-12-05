import io

from .byte_source import ByteSource, ByteSourceFactory
from ..utils import get_cache, save_cache, confirm_from_console


class FileSourse(ByteSource):
    _bin_file: io.BufferedReader

    def __init__(self, file_name: Path):
        self._filename = file_name

    def setup(self):
        self._bin_file = self._filename.open("rb")

    def cleanup(self):

        self._bin_file.close()


    def read_byte(self) -> bytes:
        return self._bin_file.read(1)
    
