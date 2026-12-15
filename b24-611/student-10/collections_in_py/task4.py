
sensor_names = [
    "температура",
    "давление",
    "температура",
    "скорость",
    "давление",
]

unique_sensors = set(sensor_names)
sensors_count = len(unique_sensors)

print(unique_sensors)
print(f"Количество различных датчиков: {sensors_count}")
