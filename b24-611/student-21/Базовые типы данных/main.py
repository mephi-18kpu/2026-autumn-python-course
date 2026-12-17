def count_positive_measurements(values):
    return sum(1 for x in values if x > 0)

def select_high_measurements(values, threshold):
    return [x for x in values if x > threshold]

measurements = [-2.0, 0.0, 3.5, 7.1]
positive_count = count_positive_measurements(measurements)
print(positive_count)

measurements = [12.5, 31.0, 28.4, 35.2]
high_measurements = select_high_measurements(measurements, 30.0)
print(high_measurements)

error_codes = [101, 205, 101, 404, 205, 101]
error_counts = {}
for code in error_codes:
    error_counts[code] = error_counts.get(code, 0) + 1
print(error_counts)

sensor_names = [
    "температура",
    "давление",
    "температура",
    "скорость",
    "давление",
]
unique_sensors = set(sensor_names)
print(len(unique_sensors))

first_values = [1, 2]
second_values = first_values.copy()
second_values.append(3)
print(first_values)
