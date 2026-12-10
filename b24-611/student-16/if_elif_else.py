number = int(input("Введите только целое число: "))

if number % 2 == 0:
    print(f"Число {number} четное")
else:
    print(f"Число {number} не четное")

if number == 0:
    print(f"Вы ввели ноль")
elif number < 0:
    print(f"Вы ввели отрицательное число")
