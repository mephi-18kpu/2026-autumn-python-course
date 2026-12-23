cases = ("2", "0", "2.5")

for raw_value in cases:
    print(f"--- Вход: {raw_value!r} ---")
    try:
        print("Читаем количество билетов")
        quantity = int(raw_value)
        print(f"Билетов выбрано: {quantity}")
    except ValueError as error:
        print(f"ValueError: {error}")
