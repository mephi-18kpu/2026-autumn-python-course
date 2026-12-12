from abc import ABC, abstractmethod


class ByteSource(ABC):

    @abstractmethod
    def setup(self):
        """ Метод для настройки источника данных """
        pass

    @abstractmethod
    def cleanup(self):
        """ Метод для завершения работы с источником данных """
        pass

    @abstractmethod
    def read_byte(self):
        """ Метод получения очередного байта данных """
        pass

    def __enter__(self) -> 'ByteSource':
        """ Метод для начала работы в контекстном менеджере """
        self.setup()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """ Метод для завершения работы в контекстном менеджере """
        self.cleanup()
        return False


class ByteSourceFactory(ABC):

    @abstractmethod
    def get_byte_source(self) -> ByteSource:
        """ Метод для получения экземпляра источника данных """
        pass

    @abstractmethod
    def _load_byte_source_params_from_console(self) -> None:
        """ Метод для получения параметров для источника данных """
        pass
