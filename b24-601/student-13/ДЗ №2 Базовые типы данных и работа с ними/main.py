def count_positive_measurements(values):
    return len([x for x in values if x > 0])


def select_high_measurements(values, threshold):
    return [x for x in values if x > threshold]


def count_error_codes(codes):
    result = {}
    for code in codes:
        result[code] = result.get(code, 0) + 1
    return result


def main():
    readings = [-2.0, 0.0, 3.5, 7.1]
    print("Положительных измерений:", count_positive_measurements(readings))

    readings = [12.5, 31.0, 28.4, 35.2]
    print("Выше порога:", select_high_measurements(readings, 30))

    errors = [101, 205, 101, 404, 205, 101]
    print("Частота ошибок:", count_error_codes(errors))

    sensors = ["температура", "давление", "температура", "скорость", "давление"]
    unique = set(sensors)
    print("Разных датчиков:", len(unique))

    first_values = [1, 2]
    second_values = first_values[:]
    second_values.append(3)
    print("Исходный список:", first_values)
    print("Копия:", second_values)


if __name__ == "__main__":
    main()
