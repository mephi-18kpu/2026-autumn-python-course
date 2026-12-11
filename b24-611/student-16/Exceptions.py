

print("Читаем количество билетов")
quantity = int("2")
print(f"Билетов выбрано: {quantity}")

print("Читаем количество билетов")
quantity = int("0")
print(f"Билетов выбрано: {quantity}")


#print("Читаем количество билетов")
#quantity = int("2.5")
#print(f"Билетов выбрано: {quantity}")

'''def calculate_total(quantity_text: str, ticket_price: int) -> int:
    """Рассчитать стоимость билетов по количеству и цене."""
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    """Вывести стоимость выбранных билетов."""
    total = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {total} руб.")


show_total("2")
show_total("много")
show_total("3")
print("Готово")'''

'''dividend = 360
divisor_text = input("Введите делитель: ")

try:
    divisor = int(divisor_text)
    quotient = dividend / divisor
except ValueError as error:
    print(f"Введите целое число ({error})")
except ZeroDivisionError:
    print("На ноль делить нельзя")
else:
    print(f"Частное: {quotient}")
finally:
    print("Попытка деления завершена")

print("Следующая команда")'''


def parse_seat_number(text: str) -> int:
    try:
        seat = int(text)
    except ValueError as error:
        raise ValueError(f"Номер места должен быть целым числом, получено {text!r}") from error

    if not 1 <= seat <= 30:
        raise ValueError("Номер места должен быть от 1 до 30")

    return seat


print(f"Номера мест {parse_seat_number('1')} и {parse_seat_number('30')}")
try:
    parse_seat_number("31")
except ValueError as err:
    print(f"Ошибка диапозона: {err}")

try:
    parse_seat_number("пятое")
except ValueError as err:
    print(f"ошибка преобразования: {err}")
    print(f"Исходная причина: {err.__cause__!r}")


from pathlib import Path

message_path = Path("message.txt")

try:
    with message_path.open("r", encoding="utf-8") as file:
        message = file.read().strip()
        if not message:
            raise ValueError("Файл не содержит сообщения")
        print(message)
except ValueError as error:
    print(error)

print(file.closed)
