"""Определение чётности введённого целого числа."""

# System imports

# External imports

# User imports

#############################################

number = int(input("Введите целое число: "))

if number % 2 == 0:
    print(f"Число {number} — чётное.")
else:
    print(f"Число {number} — нечётное.")

