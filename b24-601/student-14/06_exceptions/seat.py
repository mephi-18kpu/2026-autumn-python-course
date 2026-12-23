def parse_seat_number(text: str) -> int:
    try:
        number = int(text)
    except ValueError as error:
        raise ValueError(f"Номер места должен быть целым числом, получено {text!r}") from error
    if not 1 <= number <= 30:
        raise ValueError("Номер места должен быть от 1 до 30")
    return number


if __name__ == "__main__":
    print(parse_seat_number(input("Номер места: ")))
