# Задание 1
def count_positive_measurements(measurements):
    count = 0
    for value in measurements:
        # Ноль сюда не входит.
        if value > 0:
            count += 1
    return count


# Задание 2
def select_high_measurements(measurements, threshold):
    # Собираю ответ отдельно, чтобы исходный список остался как был.
    result = []
    for value in measurements:
        if value > threshold:
            result.append(value)
    return result


# Задание 3
def count_error_codes(error_codes):
    counts = {}
    for code in error_codes:
        # Если код встретился впервые, завожу для него счётчик.
        if code not in counts:
            counts[code] = 0
        counts[code] += 1
    return counts


if __name__ == "__main__":
    print(count_positive_measurements([-2.0, 0.0, 3.5, 7.1]))
    print(select_high_measurements([12.5, 31.0, 28.4, 35.2], 30.0))
    print(count_error_codes([101, 205, 101, 404, 205, 101]))

    # Задание 4
    sensor_names = ["температура", "давление", "температура", "скорость", "давление"]
    # В множестве каждое название останется один раз.
    unique_names = set(sensor_names)
    print("Количество различных датчиков:", len(unique_names))

    # Задание 5. При обычном присваивании оба имени указывают на один список.
    # Тогда после append(3) первый список тоже стал бы [1, 2, 3].
    first_values = [1, 2]
    second_values = first_values.copy()
    second_values.append(3)
    print(first_values)
    print(second_values)
