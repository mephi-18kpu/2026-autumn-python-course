"""Чтение чисел из консоли для фабрик траекторий."""

# System imports
from math import isfinite

# External imports

# User imports

#############################################


def read_float(prompt: str, *, positive: bool = False) -> float:
    """Прочитать конечное вещественное число, повторяя запрос при ошибке.

    Args:
        prompt: Приглашение к вводу.
        positive: Требовать, чтобы число было строго больше нуля.

    Returns:
        Введённое число.
    """
    while True:
        text = input(prompt)
        try:
            value = float(text)
        except ValueError:
            print("Введите число, например 2 или 1.5.")
            continue

        # float() принимает также "nan" и "inf", поэтому конечность проверяем отдельно.
        if not isfinite(value):
            print("Число должно быть конечным.")
        elif positive and value <= 0.0:
            print("Число должно быть больше нуля.")
        else:
            return value
