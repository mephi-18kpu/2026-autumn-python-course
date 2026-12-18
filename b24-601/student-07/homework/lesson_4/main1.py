from calculations import calculate_power
from calculations import calculate_resistance

a = float(input('введите напряжение'))
b = float(input('введите силу тока'))

print(calculate_resistance(a,b))
print(calculate_power(a,b))

