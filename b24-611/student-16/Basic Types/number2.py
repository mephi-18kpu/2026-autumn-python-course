def select_high_measurements(measurments: list[float], limit: float) -> list:
    high_numb = []
    for numb in measurments:
        if numb > limit:
            high_numb.append(numb)
    return high_numb

measurements = [12.5, 31.0, 28.4, 35.2]
high_measurements = select_high_measurements(measurements, 30.0)

print(high_measurements)
