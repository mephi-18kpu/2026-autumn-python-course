def confirm_from_console() -> bool:
    chose = input("введите 1 для подтверждения, 0 для отказа:\t")
    if chose in ['1']:
        return True
    elif chose in ['0']:
        return False
    else:
        print("ошибка ввода!")
        return confirm_from_console()


"""
Пакет для работ с источниками данных

"""

# -------------------------------------------

from .byte_source import ByteSource, ByteSourceFactory

# -------------------------------------------

__all__ = [
    "ByteSource"
    "ByteSourceFactory"
]

# ---------------------------
