from abc import ABC, abstractmethod


class ByteSource(ABC):

    @abstractmethod
    def setup(self):
        """source setup"""
        pass

    @abstractmethod
    def cleanup(self):
        """end interaction with source"""
        pass

    @abstractmethod
    def read_byte(self):
        """get byte"""
        pass

    def __enter__(self) -> 'ByteSource':
        """enter context manager"""
        self.setup()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """exit context manager"""
        self.cleanup()
        return False


class ByteSourceFactory(ABC):

    @abstractmethod
    def get_byte_source(self) -> ByteSource:
        """get source"""
        pass

    @abstractmethod
    def _load_byte_source_params_from_console(self) -> None:
        """get source params"""
        pass


