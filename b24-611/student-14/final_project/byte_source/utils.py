import json
from pathlib import Path

_cache_filename = Path(__file__).resolve().parent / 'cache.json'

def get_cache() -> dict[str, object]:
    loaded_data={
        # "ComPort":{
        #     "port":{
        #         "name":"",
        #         "desc":"",
        #         "hwid":"",
        #         "baud_rate":0
        #       }
        #     }


        }
    try:
        if _cache_filename.is_file():
            with _cache_filename


def confirm_from_console() -> None:
    chose = input("1 подтверждение 0 отказ")
    if chose in ['1']:
        return True
    elif chose in ['0']:
        return False
    else:
        print('error')
        return confirm_from_console()
