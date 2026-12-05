import json
from pathlib import Path

from PIL.FontFile import WIDTH

#path to cache file
_cache_filename = Path(__file__).resolve() / 'cache.json'


def confirm_from_console():
    chose = input("Enter 1 to confirm, 0 to decline:\t")
    if chose in ['1', 'y']:
        return True
    elif chose in ['0', 'n']:
        return False
    else:
        print("wrong input!")
        return confirm_from_console()


def get_cache() -> dict[str, object]:
    loaded_data = {
        'ComPort': {
            #'Port': {
            #    'name': '',
            #    'desc': '',
            #    'hwid': '',
            #    'baud_rate': '',
            #}
        },
        'FileSource': {
        #   'filename': ''
        }
    }

    try:
        if _cache_filename.is_file():
            with _cache_filename.open("r", encoding="utf-8") as file:
                loaded_data = json.load(file)
    except Exception as err:
        print(err)

    return loaded_data


def save_cache(cache: dict[str, object]):
    with _cache_filename.open("w", encoding= "utf-8") as file:
        json.dump(cache, file, ensure_ascii=False, indent=4)
