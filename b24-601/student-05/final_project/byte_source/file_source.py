import os
import io

from pathlib import Path

from  ..utils import get_cache
from .byte_source import ByteSourceFactory, ByteSource


class FileSource(ByteSource):
    _bin_file: io.BufferedRandom

    def __init__(self, file_name: Path):
        self._filename = file_name

    def setup(self):
        self._bin_file = self._filename.open()

    def cleanup(self):
        self._bin_file.close()

    def read_byte(self):
        return self._bin_file.read(1)

class FileSourceFactory(ByteSourceFactory):
    _filename: Path

    def __init__(self):
        self._cache_data = get_cache()

        try:
            _cache_filename = self._cache_data['FileSource']['filename']
            print(f"Использовать файл {_cache_filename} в качестве источника данных?")
            user_confirmation = confirm_from_console()
