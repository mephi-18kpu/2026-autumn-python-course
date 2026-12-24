def parse_seat_number(text: str) -> int:
    try:
        number = int(text)
    except ValueError as error:
        raise ValueError("Номер места должен быть целым числом") from error

    if not 1 <= number <= 30:
        raise ValueError("Номер места должен быть от 1 до 30")
    return number


if __name__ == "__main__":
    for text in ["1", "30", "31", "пятое"]:
        try:
            print(parse_seat_number(text))
        except ValueError as error:
            print(error)
            if error.__cause__ is not None:
                print("Причина:", error.__cause__)
