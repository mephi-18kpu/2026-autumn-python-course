"""Самостоятельные задания: базовые типы данных и работа с ними."""

# System imports

# External imports

# User imports

#############################################


def count_positive_measurements(measurements: list[float]) -> int:
    """Подсчитывает строго положительные измерения."""
    positive_count = 0

    for measurement in measurements:
        # Строгое неравенство: 0.0 положительным числом не считается.
        if measurement > 0.0:
            positive_count = positive_count + 1

    return positive_count


def select_high_measurements(
    measurements: list[float],
    threshold: float,
) -> list[float]:
    """Возвращает новый список измерений, строго превышающих порог."""
    high_measurements = []

    for measurement in measurements:
        if measurement > threshold:
            high_measurements.append(measurement)

    # Исходный список не изменяется: результат накапливается в новом.
    return high_measurements


def count_error_codes(error_codes: list[int]) -> dict[int, int]:
    """Подсчитывает, сколько раз встретился каждый код ошибки."""
    error_counts = {}

    for error_code in error_codes:
        # get(ключ, 0) возвращает 0, если ключа ещё нет,
        # поэтому отдельная ветка для первого появления не нужна.
        error_counts[error_code] = error_counts.get(error_code, 0) + 1

    return error_counts


# Задание 1.
measurements = [-2.0, 0.0, 3.5, 7.1]
positive_count = count_positive_measurements(measurements)
print(f"Задание 1: {positive_count}")  # 2

# Задание 2.
measurements = [12.5, 31.0, 28.4, 35.2]
high_measurements = select_high_measurements(measurements, 30.0)
print(f"Задание 2: {high_measurements}")  # [31.0, 35.2]
print(f"Исходный список не изменился: {measurements}")

# Задание 3.
error_codes = [101, 205, 101, 404, 205, 101]
error_counts = count_error_codes(error_codes)
print(f"Задание 3: {error_counts}")  # {101: 3, 205: 2, 404: 1}

# Задание 4.
sensor_names = [
    "температура",
    "давление",
    "температура",
    "скорость",
    "давление",
]
unique_sensor_names = set(sensor_names)
print(f"Задание 4: {unique_sensor_names}")
print(f"Количество различных датчиков: {len(unique_sensor_names)}")  # 3

# Задание 5.
# Исходная программа: имя second_values привязывается к тому же объекту list,
# что и first_values. Присваивание копию не создаёт, поэтому append через одно
# имя виден через другое, и print(first_values) выводит [1, 2, 3].
first_values = [1, 2]
second_values = first_values
second_values.append(3)
print(f"Задание 5, до исправления: {first_values}")  # [1, 2, 3]
print(f"Один и тот же объект: {first_values is second_values}")  # True

# Исправление: copy() создаёт новый список с теми же элементами.
first_values = [1, 2]
second_values = first_values.copy()
second_values.append(3)
print(f"Задание 5, после исправления: {first_values}")  # [1, 2]
print(f"second_values: {second_values}")  # [1, 2, 3]
print(f"Один и тот же объект: {first_values is second_values}")  # False
