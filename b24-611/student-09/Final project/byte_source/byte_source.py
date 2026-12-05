#System imports
from abc import abstractmethod


#External imports

#User imports

######################

class ByteSource(ABC):

    @abstractmethod
    def setup(self):
        pass

    @abstractmethod
    def cleanup(self):
        pass

    @abstractmethod
    def read_byte(self) -> bytes:
        pass

    def __enter__(self) -> 'ByteSource':
        self.setup()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.cleanup()
        return False

class ByteSourceFactory(ABC):

    @abstractmethod
    def get_byte_source(self)-> ByteSource:
        pass

    @abstractmethod
    def _load_byte_source_param_from_console(self):
        pass
