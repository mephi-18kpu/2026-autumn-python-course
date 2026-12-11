def show_total(x):
    result = int(x) * 2
    print(f"Билетов выбрано: {result}")

show_total("2")      # Билетов выбрано: 4
show_total("много")  # ValueError
show_total("3")      # Не выполнится
print("Готово")      # Не выполнится