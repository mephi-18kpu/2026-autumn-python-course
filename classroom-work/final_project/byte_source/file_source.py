import io
from pathlib import Path

from .byte_source import ByteSource, ByteSourceFactory
from ..utils import get_cache, save_cache, confirm_from_console


class FileSource(ByteSource):
    _bin_file: io.BufferedReader

    def __init__(self, file_name: Path):
        self._filename = file_name

    def setup(self):
        self._bin_file = self._filename.open("rb")

    def cleanup(self):
        self._bin_file.close()

    def read_byte(self) -> bytes:
        return self._bin_file.read(1)


class FileSourceFactory(ByteSourceFactory):
    _filename: Path

    def __init__(self):
        self._cache_data = get_cache()

        try:
            _cache_filename = self._cache_data["FileSource"]["filename"]
            print(f"Использовать файл {_cache_filename} в качестве источника данных?")
            _user_confirmation = confirm_from_console()
            if _user_confirmation:
                _cache_file_path = Path(_cache_filename).resolve()
                if _cache_file_path.is_file():
                    self._filename = _cache_file_path
                else:
                    print(f'Не удалось найти файл {_cache_file_path}!')
                    self._load_byte_source_params_from_console()
            else:
                self._load_byte_source_params_from_console()

        except KeyError:
            self._load_byte_source_params_from_console()

    def get_byte_source(self) -> FileSource:
        if self._filename:
            return FileSource(self._filename)
        else:
            raise RuntimeError("Имя файла не задано!")

    def _load_byte_source_params_from_console(self) -> None:
        user_filename = input("Введите абсолютный путь к файлу с записанными данными:\n")
        user_filename = Path(user_filename).resolve()

        if user_filename.is_file():
            self._filename = user_filename
            self._cache_data["FileSource"]["filename"] = user_filename
        else:
            print(f"Не удалось найти файл '{user_filename}'!\n"
                  f"Проверьте корректность ввода!\n")
            exit(1)


if __name__ == "__main__":
    factory = FileSourceFactory()
    print(factory._filename)