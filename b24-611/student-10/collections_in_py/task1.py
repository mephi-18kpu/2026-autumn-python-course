def count_positive_measurements(measurements: list[float]) -> int:
    """Возвращает количество положительных значений в списке."""
    count = 0

    for value in measurements:
        if value > 0:
            count = count + 1

    return count


measurements = [-2.0, 0.0, 3.5, 7.1]
positive_count = count_positive_measurements(measurements)
print(positive_count)

