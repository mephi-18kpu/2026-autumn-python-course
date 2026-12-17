number = int(input("Введите целое число: "))


if number == 0:
    print("Число равно нулю")
elif number % 2 == 0:
    if number < 0:
        print("Отрицательное чётное число")
    else:
        print("Положительное чётное число")
else:
    if number < 0:
        print("Отрицательное нечётное число")
    else:
        print("Положительное нечётное число")
