try:
    number = input("Введите число: ")
    divisor = int(number)
    result = 120 / divisor
except ZeroDivisionError:
    print("На ноль делить нельзя")
except ValueError:
    print("Нужно ввести целое число")
else:
    print(f"Частное: {result}")
finally:
    print("Попытка деления завершена")

print("Следующая команда")