from typing import  Optional, Callable

from ..decoding import ImuDecoder as Decoder
from ..byte_source import ByteSource
from ..utils import confirm_from_console


class Controller:
    _byte_source: Optional[ByteSource] = None
    _decoder: Optional[Decoder] = None

    def __init__(self, stop_condition: Callable[[], bool]):
        self._stop_condition: Callable[[], bool] = stop_condition

    def set_decoder(self, decoder: Decoder):
        self._decoder = decoder

    def set_byte_source(self, byte_source: ByteSource):
        self._byte_source = byte_source

    def running(self):
        if not isinstance(self._decoder, Decoder) or isinstance(self._byte_source, ByteSource):
            raise RuntimeError("Декодер и источник данных не заданы!")

        try:
            while not self._stop_condition():
                self._decoder.byte_processing(self._byte_source.read_byte())
                print(f"\rЧтение данных... #{self._decoder.data_len}", end="", flush=True)
        except Exception as err:
            print(f"Ошибка чтения пакета #{self._decoder.data_len}\n"
                  f"Описание ошибки:\n{err}")
            print(f"Проводить анализ ошибки данных?")

            if not confirm_from_console():
                exit(1)


    def stop(self):
        self._stop_condition()
