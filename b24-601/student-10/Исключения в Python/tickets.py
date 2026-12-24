# Для "2" и "0" получим "Билетов выбрано: 2" и "Билетов выбрано: 0".
# Для "2.5" int() вызовет ValueError до вывода количества.
for text in ["2", "0", "2.5"]:
    print("Читаем количество билетов")
    try:
        quantity = int(text)
    except ValueError:
        print(f"ValueError: {text} не является целым числом")
    else:
        print(f"Билетов выбрано: {quantity}")
