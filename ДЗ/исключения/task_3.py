dividend = 360
divisor_text = input("Введите делитель: ")

try:
    divisor = int(divisor_text)
    quotient = dividend / divisor
except ValueError as error:
    print(f"Введите целое число ({error})")
#except ZeroDivisionError:
    #print("На ноль делить нельзя")
else:
    print(f"Частное: {quotient}")
finally:
    print("Попытка деления завершена")
print("Следующая команда")

#Попытка деления завершена, finally выводится, сообщение о делении на ноль пропало, вылетает ZeroDivisionError: division by zero, следом Пайтон выводит Traceback