def parse_seat_number(text: str) -> int:
    try:
        mesto = int(text)
    except ValueError as error:
        raise ValueError(f"Номер места должен быть целым числом,а на вводе {text!r}") from error

    if not 1 <= mesto <= 30:
        raise ValueError("Номер места должен быть от 1 до 30")

    return mesto

text_mesto = input("Введите номер места: ")
try:
    mesto = parse_seat_number(text_mesto)
except ValueError:
    print("Место не принято")
    raise
else:
    print(f"{mesto}")