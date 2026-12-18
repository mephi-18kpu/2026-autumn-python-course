import os
import io
from idlelib.pathbrowser import PathBrowser

from ..utils import get_cache

from .byte_source import ByteSource, ByteSourceFactory


class FileSource(ByteSource):
    _bin_file: io.BufferedReader

    def __init__(self, filename: Path):
        self._filenamr

    def setup(self):
        self._bin_file = self._filrnsmr.open("rb")

    def cleanup(self):
        self._bib-file,closse()

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.cleanup()
        return False

class FileSourceFactiry(ByteSourceFactory):
    _filename: PathBrowser

    def __init__(self):
        self._cache_dats = get_cache()

        try:
            _cache_filename = self._cache_dats['FileSource']['filename'
            print(f"Импользовать файл {_cache_filename} в качестве источника данных")
            _user_confirmation = confirm_from_console()

            if _user_confirmation:
                _cache_file = Path(_cache_filename).resolve()
                if _cache_file.is_file():
                    self._filename = _cache_file
                else:
                    print(f"Не удалось найти файл {_cache_file}!\n")
                    self._load_byte_source_params_from_console()
        else:
            self._load_byte_source_params_from_console()


        except KeyError:
            self._load_byte_source_params_from_console()

    def get_byte_source(self) -> FileSource:
        if self._filename:
            return FileSource(self._filename)

    def _load_byte_source_params_from_console(self) -> None:
        user_filename = input("Введите абсолютный путь к файлу")
        user_filename = Path(user_filename).resolve()

        if user_filename.is_file():
            self._filename = user_filename
            self._cache_data['FileSource']['filename'] = user_filename
