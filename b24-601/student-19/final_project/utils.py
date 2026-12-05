import json
from pathlib import Path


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
