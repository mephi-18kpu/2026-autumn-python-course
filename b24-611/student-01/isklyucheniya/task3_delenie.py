delimoe = 360
delitel_stroka = input("Введите делитель: ")

try:
    delitel = int(delitel_stroka)
    chastnoe = delimoe / delitel
except ValueError as oshibka:
    print(f"Введите целое число ({oshibka})")
except ZeroDivisionError:
    print("На ноль делить нельзя")
else:
    print(f"Частное: {chastnoe}")
finally:
    print("Попытка деления завершена")

print("Следующая команда")
