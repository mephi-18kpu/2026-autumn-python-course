sensor_names = [
    "температура",
    "давление",
    "температура",
    "скорость",
    "давление",
]

uniq_name = set(sensor_names)
print(uniq_name)
print(f"Количество различных датчиков: {len(uniq_name)}")
