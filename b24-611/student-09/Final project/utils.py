#System imports

#External imports
from pathlib import Path

#User imports
import json

##############

_cache_filename = Path(__file__).resolve.parent / 'cache.json'

def get_cache() -> dict[str, object]:
    loaded_data = {
        "Comport":{
            #"name": "",
            #"desc": "",
            #"hwid": "",
            #"baud_rate": ""
        },
        "FileSource":{
            #"filename": ""
        }
    }

    try _cache_filename.is_file():
        with _cache_filename.open('r', encoding="utf-8") as file:
            loaded_data=json.load(file)
    except Exception as err:
        print(err)

    return loaded_data

def save_cache(cache: dict[str, object]):
    with _cache_filename.open('w', encoding='utf-8') as file:
        json.dump(cache, file, ensure_ascii=False, indent=4)

def confirm_from_console()-> bool:
    chose=input('Введите для подтверждения, 0 для отказа ')
    if chose in ['1']:
        return True
    elif chose in ['0']:
        return True
    else:
        print('Ошибка ввода! ')
        return confirm_from_console()
