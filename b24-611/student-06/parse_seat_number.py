def parse_seat_number(text: str) -> int:
    try:
        seat_number = int(text)
    except ValueError as error:
        raise ValueError(f"Номер места должен быть целым числом, получено {text!r}") from error

    if not 0 <= seat_number <= 30:
        raise ValueError(f"Номер места вне диапазона: допустимы значения от 1 до 30")
    return seat_number


seat_number_text = input("Введите номер места: ")
try:
    seat_number = parse_seat_number(seat_number_text)
except ValueError:
    print("Отказано")
    raise
else:
    print(f"Ваш номер места: {seat_number}")
