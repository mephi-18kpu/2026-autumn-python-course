dividend = 360
divisor_text = input("Введите делитель: ")
try:
    divisor = int(divisor_text)
    quotient = dividend / divisor
except ValueError:
    print("Введите целое число")
except ZeroDivisionError:
    print("На ноль делить нельзя")
else:
    print(f"Частное: {quotient}")
finally:
    print("Попытка деления завершена")

# Без except ZeroDivisionError при вводе 0 сработает finally.
# Затем необработанная ошибка прервёт программу до следующего print.
print("Следующая команда")
