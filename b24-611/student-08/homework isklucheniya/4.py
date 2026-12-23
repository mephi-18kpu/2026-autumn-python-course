def parse_seat_number(text: str) -> int:
    """Преобразовать строку в номер места в диапазоне от 1 до 30."""
    try:
        seat_number = int(text)
    except ValueError as error:
        raise ValueError(f"Некорректный номер места: {text!r}") from error

    if not 1 <= seat_number <= 30:
        raise ValueError("Номер места должен быть в диапазоне от 1 до 30")

    return seat_number
