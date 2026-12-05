from abc import abstractmethod, ABC

from types import TracebackType


class ByteSource(ABC):

    @abstractmethod
    def setup(self):
        """Метод настройки источника"""
        pass

    @abstractmethod
    def cleanup(self):
        """Метод завершения работы с источником"""
        pass

    @abstractmethod
    def read_byte(self):
        """Метод чтения источника"""
        pass

    def __enter__(self) -> 'ByteSoutce':
        """Метод начала работы в контекстном менеджере"""
        self.setup()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Метод завершения работы в контекстном менеджере"""
        self.cleanup()
        return False


class ByteSourceFactory(ABC):

    @abstractmethod
    def get_byte_source(self):
        """Метод получения экземпляра источника данных"""
        pass

    @abstractmethod
    def _load_byte_source_params_from_console(self) -> None:
        """Метод получения параметров источника данных"""
        pass
