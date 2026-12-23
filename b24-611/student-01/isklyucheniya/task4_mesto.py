def parse_seat_number(text: str) -> int:
    """Проверить и вернуть номер места в зале (от 1 до 30)."""
    try:
        nomer = int(text)
    except ValueError as ishodnaya_oshibka:
        raise ValueError(
            f"Некорректный номер места: {text!r}"
        ) from ishodnaya_oshibka

    if not 1 <= nomer <= 30:
        raise ValueError("Номер места должен быть в диапазоне от 1 до 30")

    return nomer


proverki = ("1", "30", "31", "пятое")
for stroka in proverki:
    try:
        mesto = parse_seat_number(stroka)
    except ValueError as oshibka:
        print(f"{stroka!r} -> ошибка: {oshibka} (причина: {oshibka.__cause__})")
    else:
        print(f"{stroka!r} -> место {mesto}")
