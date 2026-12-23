from pathlib import Path
from tempfile import TemporaryDirectory
import traceback
import sys


# Задание 1

def task1():
    for text in ("2", "0", "2.5"):
        try:
            print("Читаем количество билетов")
            quantity = int(text)
            print(f"Билетов выбрано: {quantity}")
        except ValueError as error:
            print(f"ValueError: {error}")


# Задание 2

def calculate_total(quantity_text, ticket_price=350):
    return int(quantity_text) * ticket_price


def show_total(quantity_text):
    print(f"К оплате: {calculate_total(quantity_text)} руб.")


# Задание 3

def task3(text, handle_zero=True):
    try:
        divisor = int(text)
        quotient = 360 / divisor
    except ValueError as error:
        print(f"Введите целое число ({error})")
    except ZeroDivisionError:
        if not handle_zero:
            raise
        print("На ноль делить нельзя")
    else:
        print(f"Частное: {quotient}")
    finally:
        print("Попытка деления завершена")

    print("Следующая команда")


# Задание 4

def parse_seat_number(text):
    try:
        number = int(text)
    except ValueError as error:
        raise ValueError(
            f"Некорректный номер места: {text}"
        ) from error

    if not 1 <= number <= 30:
        raise ValueError("Номер места должен быть от 1 до 30")

    return number


# Задание 5

def read_message(path):
    try:
        with path.open("r", encoding="utf-8") as file:
            message = file.read().strip()

            if not message:
                raise ValueError("Файл не содержит сообщения")

            print(message)

    except ValueError as error:
        print(error)

    print(file.closed)


if __name__ == "__main__":
    print("Задание 1")
    task1()

    print("\nЗадание 2")
  
    try:
        show_total("2")
        show_total("много")
        show_total("3")
        print("Готово")
    except ValueError:
        traceback.print_exc(file=sys.stdout)

    print("\nЗадание 3")

    for text in ("3", "0", "три"):
        task3(text)

    try:
        task3("0", handle_zero=False)
    except ZeroDivisionError as error:
        print(type(error).__name__)

    print("\nЗадание 4")

    for text in ("1", "30", "31", "пятое"):
        try:
            print(parse_seat_number(text))
        except ValueError:
            traceback.print_exc(file=sys.stdout)

    print("\nЗадание 5")

    with TemporaryDirectory() as directory:
        path = Path(directory) / "message.txt"

        for content in ("Добро пожаловать!", ""):
            path.write_text(content, encoding="utf-8")
            read_message(path)
