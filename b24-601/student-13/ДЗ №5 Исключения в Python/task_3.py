def divide(number):
    try:
        divisor = int(input("На какое число разделить? "))
        result = number / divisor
    except ZeroDivisionError:
        print("На ноль делить нельзя")
    except ValueError:
        print("Нужно ввести целое число")
    else:
        print("Частное:", result)
    finally:
        print("Попытка деления завершена")
    print("Следующая команда")


divide(360)
