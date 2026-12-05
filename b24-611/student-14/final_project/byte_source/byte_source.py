from  abc import ABC, abstractmethod


class Byte_Source(ABC):
    @abstractmethod
    def setup(self):
        pass

    @abstractmethod
    def cleanup(self):
        pass

    @abstractmethod
    def read_byte(self):
        pass

    def __enter__(self)-> 'ByteSource':
        self.setup()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.cleanup()
        return False

class ByteSourceFactory(ABC):
    @abstractmethod
    def get_byte_source(self) -> Byte_Source:
        pass

    def _load_byte_source_params_from_console(self)-> None:
        pass
