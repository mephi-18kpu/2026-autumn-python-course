def count_positive_measurements(measurements: list[float]) -> int:
    count = 0
    for value in measurements:
        if value > 0:
            count += 1
    return count


def select_high_measurements(measurements: list[float], threshold: float) -> list[float]:
    result = []
    for value in measurements:
        if value > threshold:
            result.append(value)
    return result


def count_error_codes(error_codes: list[int]) -> dict[int, int]:
    counts = {}
    for code in error_codes:
        if code not in counts:
            counts[code] = 0
        counts[code] += 1
    return counts


print(count_positive_measurements([-2.0, 0.0, 3.5, 7.1]))
print(select_high_measurements([12.5, 31.0, 28.4, 35.2], 30.0))
print(count_error_codes([101, 205, 101, 404, 205, 101]))

sensor_names = ["температура", "давление", "температура", "скорость", "давление"]
unique_names = set(sensor_names)
print(len(unique_names))

# При second_values = first_values оба имени указывают на один список.
# После append(3) через любое имя виден результат [1, 2, 3].
first_values = [1, 2]
second_values = first_values.copy()
second_values.append(3)
print(first_values)
print(second_values)
