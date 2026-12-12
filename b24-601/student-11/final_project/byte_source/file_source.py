import os
import io

from pathlib import Path

from .byte_source import ByteSourceFactory, ByteSource
from ..utils import get_cash, save_cache, confirm_from_console

class FileSource(ByteSource):

    _bin_file: io.BufferedReader

    def __init__(self, file_name: Path):
        self._filename = file_name

    def setup(self):
        self._bin_file = self._filename.open("rb")

    def clean_up(self):
        self._bin_file.close()

    def read_byte(self):
        self._bin_file.read(1)


class FileSourceFactory(ByteSourceFactory):

    _filename: Path

    def __init__(self):
        self._cache_data = get_cash()

        try:
            _cache_filename = self._cache_data['FileSource']['filename']
            print(f"Использоваь файл {_cache_filename} в качестве источника данных?")
            _user_confirmation = confirm_from_console()
        except:
            ...

    def get_byte_source(self) -> ByteSource:
        ...

    def _load_byte_source_params_from_console(self) -> None:
        pass
