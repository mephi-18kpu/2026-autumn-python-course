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


if __name__ == "__main__":
    measurements = [-2.0, 0.0, 3.5, 7.1]
    print("Положительных значений:", count_positive_measurements(measurements))

    measurements = [12.5, 31.0, 28.4, 35.2]
    print("Выше порога:", select_high_measurements(measurements, 30.0))

    error_codes = [101, 205, 101, 404, 205, 101]
    counts = {}
    for code in error_codes:
        if code not in counts:
            counts[code] = 0
        counts[code] += 1
    print(counts)

    sensor_names = ["температура", "давление", "температура", "скорость", "давление"]
    unique_sensors = set(sensor_names)
    print("Различных датчиков:", len(unique_sensors))

    # При second_values = first_values оба имени указывают на один список.
    # Тогда после append(3) увидим [1, 2, 3] и в first_values.
    first_values = [1, 2]
    second_values = first_values.copy()
    second_values.append(3)
    print(first_values)
    print(second_values)
