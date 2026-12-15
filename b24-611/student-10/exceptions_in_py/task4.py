def parse_seat_number(text: str) -> int:
    try:
        place = int(text)
    except ValueError as error:
        raise ValueError(
            f"Место должно быть целым числом, получено {text!r} ({error})"
        ) from error

    if not 1 <= place <= 30:
        raise ValueError(f"Место должно быть от 1 до 30, получено {place}")

    return place

text = input("Input place: ")
try:
    n = parse_seat_number(text)
    print("Номер места", n)
except ValueError as e:
    print(f"Ошибка: {e}")


