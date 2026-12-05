from abc import ABC, abstractmethod

from types import TracebackType


class ByteSource(ABC):

    @abstractmethod
    def setup(self):
        """ Настройка """
        pass

    @abstractmethod
    def clean_up(self):
        """ Завершение """
        pass

    @abstractmethod
    def read_byte(self):
        """ Чтение """
        pass

    def __enter__(self) -> 'ByteSource':
        """ Начало работы """
        self.setup()
        return self

    def __exit__(self, exc_type: type[BaseException] | None, exc_val: BaseException | None, exc_tb: TracebackType | None):
        """ Конец работы """
        self.clean_up()
        return False


class ByteSourceFactory(ABC):

    @abstractmethod
    def get_byte_source(self) -> ByteSource:
        pass

    @abstractmethod
    def _load_byte_source_params_from_console(self) -> None:
        pass
