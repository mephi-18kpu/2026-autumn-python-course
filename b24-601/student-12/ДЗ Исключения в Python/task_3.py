divisor_text = input("Введите делитель: ")

try:
    divisor = int(divisor_text)
    quotient = 360 / divisor
except ValueError:
    print("Введите целое число")
except ZeroDivisionError:
    print("На ноль делить нельзя")
# Сюда попадаю, только если удалось и прочитать число, и поделить.
else:
    print(f"Частное: {quotient}")
finally:
    print("Попытка деления завершена")

# Без except ZeroDivisionError при вводе 0 блок finally всё равно выполнится.
# Затем необработанная ошибка остановит программу до следующей строки.
print("Следующая команда")
