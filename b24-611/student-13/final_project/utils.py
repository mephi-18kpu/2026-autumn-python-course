import json
from pathlib import Path

_cache_filename_ = Path(__file__).resolve().parent / "cache.json"

def get_cache() -> dict[str, object]:
    loaded_data = {
        "ComPort": {
            # "port": {
            #     "name": "",
            #     "desc": "",
            #     "nwid": "",
            #     "baud_rate": 0,
            #}
        },
        "FileSourse": {
            # "filename": ""
        }
    }


def confirms_from_console() -> bool:
    chose = input("Введите 1 для подтверждения и 0 для отказа: ")
    if chose in ['1']:
        return True
    elif chose in ["0"]:
        return False
    else:
        print("Ошибка ввода")
        return confirms_from_console()
