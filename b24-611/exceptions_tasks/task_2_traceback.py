"""Задание 2. Распространение исключения и traceback."""

# System imports

# External imports

# User imports

#############################################


def calculate_total(quantity_text: str, ticket_price: int) -> int:
    """Рассчитать стоимость билетов по количеству и цене."""
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    """Вывести стоимость выбранных билетов."""
    total = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {total} руб.")


# Ожидаемый вывод до трассировки:
#   К оплате: 700 руб.
# Вызов show_total("много") возбуждает ValueError в int(). Обработчиков нет,
# поэтому исключение проходит calculate_total() и show_total() и доходит до
# верхнего уровня. Вызов show_total("3") и print("Готово") не выполняются.
#
# В трассировке запись с <module> указывает на строку show_total("много"),
# а ближайшая к ошибке запись - на операцию int(quantity_text) внутри
# calculate_total().
show_total("2")
show_total("много")
show_total("3")
print("Готово")
