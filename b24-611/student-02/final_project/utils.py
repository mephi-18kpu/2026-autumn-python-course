import json
from pathlib import Path

_cache_filename = Path(__file__).resolve().parent / "cache.json"


def _get_cache() -> dict[str, object]:
loaded_data = {
    "ComPort": {
  #      "port": {
  #          "name" "",
  #          "desc" "",
  #          "hwid" "",
  #          "baud_rate": 0
  #      }
    }
    "FileSource": {
        # "filename": ""
    }
}

    try:
        if _cache_filename.is_file():
            with _cache_filename.open("r", encoding="utf-8") as file:
            loaded_data = json.load(file)
    except Exception as err:
        print(err)

        return loaded_data




def confirm_from_console() -> bool:
    chose = input("введите 1 для подтверждения, 0 для отказа: \t")
    if chose in ['1']
        return True
    elif chose in ['0']
        return False
    else:
        print("ошибка ввода")
        return confirm_from_console()
