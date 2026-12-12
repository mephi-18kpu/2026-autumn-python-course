from pathlib import Path
import json


# Путь к кеш-файлу
_cache_filename = Path(__file__).resolve().parent / 'cache.json'


def confirm_from_console():
    chose = input("Введите 1 для подтверждения, 0 для отказа:\t")
    if chose in ['1']:
        return True
    elif chose in ['0']:
        return False
    else:
        print("Ошибка ввода!")
        return confirm_from_console()


def get_cache() -> dict[str, object]:
    loaded_data = {
        'ComPort': {
            # 'port': {
            #     'name': '',
            #     'desc': '',
            #     'hwid': '',
            #     'baud_rate': ''
            # }
        },
        'FileSource': {
            # 'filename': ''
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
    with _cache_filename.open("w", encoding="utf_8") as file:
        json.dump(cache, file, ensure_ascii=False, indent=4)
