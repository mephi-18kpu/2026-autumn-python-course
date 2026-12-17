"""Задание 4. Проверка номера места."""

# System imports

# External imports

# User imports

#############################################

MIN_SEAT = 1
MAX_SEAT = 30


def parse_seat_number(text: str) -> int:
    """Преобразовать строку в номер места в зале.

    Args:
        text: Номер места, введённый пользователем.

    Returns:
        Целый номер места от 1 до 30.

    Raises:
        ValueError: Ввод нельзя преобразовать в целое число или число вне
            диапазона от 1 до 30.
    """
    try:
        seat = int(text)
    except ValueError as error:
        # from error сохраняет исходную ошибку int() как причину (__cause__).
        raise ValueError(f"Номер места должен быть целым числом, получено {text!r}") from error

    if not MIN_SEAT <= seat <= MAX_SEAT:
        raise ValueError(f"Номер места должен быть от {MIN_SEAT} до {MAX_SEAT}, получено {seat}")

    return seat


for text in ("1", "30", "31", "0", "пятое"):
    try:
        seat = parse_seat_number(text)
    except ValueError as error:
        print(f"{text!r}: ValueError: {error}")
        if error.__cause__ is not None:
            print(f"    причина: {error.__cause__!r}")
    else:
        print(f"{text!r}: место {seat}")
