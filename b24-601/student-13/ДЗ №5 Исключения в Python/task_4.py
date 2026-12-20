def parse_seat_number(text):
    try:
        seat = int(text)
    except ValueError as cause:
        raise ValueError(f"Номер места должен быть целым числом, получено {text!r}") from cause

    if 1 <= seat <= 30:
        return seat
    raise ValueError("Выберите место от 1 до 30")


if __name__ == "__main__":
    for value in ["1", "30", "31", "пятое"]:
        try:
            seat = parse_seat_number(value)
        except ValueError as error:
            print(error)
        else:
            print("Место", seat)
