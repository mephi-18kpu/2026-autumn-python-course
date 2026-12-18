def parse_seat_number(text: str) -> int:

    try:
        seat = int(text)
    except ValueError as error:
        raise ValueError(
            f"Номер места должен быть целым числом, получено {text!r}"
        ) from error

    if not 1 <= seat <= 30:
        raise ValueError("Номер места должен быть в диапазоне от 1 до 30")

    return seat


# Проверка всех случаев из задания
for test_input in ("1", "30", "31", "пятое"):
    try:
        result = parse_seat_number(test_input)
        print(f"Вход {test_input!r} -> место №{result}")
    except ValueError as err:
        print(f"Вход {test_input!r} -> ошибка ValueError: {err}")
        if err.__cause__ is not None:
            print(f"   Исходная причина: {type(err.__cause__).__name__}: {err.__cause__}")
