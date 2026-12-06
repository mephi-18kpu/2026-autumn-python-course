"""
Задание 1
"""
print("Читаем количество билетов")
for element in ("2", "0", "2.5"):
    try:
        quantity = int(element)
        print(f"Билетов выбрано: {quantity}")
    except ValueError as error:
        print(f"Введите целое число {error}")

"""
Задание 2
"""

def calculate_total(quantity_text: str, ticket_price: int) -> int:
    """Рассчитать стоимость билетов по количеству и цене."""
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    """Вывести стоимость выбранных билетов."""
    total = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {total} руб.")

for element in ("2", "много", "3"):
    try:
        show_total(element)
    except ValueError as error:
        print(f"Введите целое число ({error})")

"""
Задание 3
"""
dividend = 360
for element in ("3", "три", "0"):
    try:
        divisor = int(element)
        quotient = dividend / divisor
    except ValueError as error:
        print(f"Введите целое число ({error})")
    except ZeroDivisionError:
        print("На ноль делить нельзя")
    else:
        print(f"Частное: {quotient}")
    finally:
        print("Следующая команда")

"""
Задание 4
"""
def parse_seat_number(text: str) -> int:
    try:
        seat_number = int(text)
    except ValueError as errors:
        raise ValueError(f"Введите целое число ({errors})")

    if not 0 <= seat_number <= 30:
        raise ValueError(f"Места могут быть от 0 до 30")

    return seat_number


for element in ("1", "30", "31", "пятое"):
    parse_seat_number(element)

"""
Задание 5
"""

from pathlib import Path

message_path = Path("message.txt")
with message_path.open("r", encoding="utf-8") as file:
    message = file.read().strip()
    if not message:
        raise ValueError("Файл не содержит сообщения")
    print(message)
