"""Задание 3. Обработка исключений при делении."""

# System imports

# External imports

# User imports

#############################################

dividend = 360
divisor_text = input("Введите делитель: ")

try:
    divisor = int(divisor_text)
    quotient = dividend / divisor
except ValueError as error:
    print(f"Введите целое число ({error})")
except ZeroDivisionError:
    print("На ноль делить нельзя")
else:
    print(f"Частное: {quotient}")
finally:
    print("Попытка деления завершена")

print("Следующая команда")

# Три запуска:
#   3    -> Частное: 120.0 / Попытка деления завершена / Следующая команда
#   0    -> На ноль делить нельзя / Попытка деления завершена / Следующая команда
#   три  -> Введите целое число (invalid literal for int() with base 10: 'три')
#           / Попытка деления завершена / Следующая команда
#
# Если убрать "except ZeroDivisionError" и ввести 0: ZeroDivisionError не
# подходит под "except ValueError", блок else пропускается, finally выполняется
# и выводит "Попытка деления завершена". Затем исключение идёт дальше, доходит
# до верхнего уровня, Python выводит трассировку и скрипт завершается, поэтому
# "Следующая команда" не появляется.
