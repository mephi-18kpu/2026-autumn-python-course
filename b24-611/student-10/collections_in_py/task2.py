
def select_high_measurements(
    measurements: list[float],
    threshold: float,
) -> list[float]:
    """Возвращает новый список значений, превышающих порог."""
    result = []

    for value in measurements:
        if value > threshold:
            result.append(value)

    return result


measurements = [12.5, 31.0, 28.4, 35.2]
high_measurements = select_high_measurements(measurements, 30.0)
print(high_measurements)
