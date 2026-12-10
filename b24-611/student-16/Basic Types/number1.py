def count_positive_measurements(measurements: list[float]) -> int:
    pos_count = 0;

    for numb in measurements:
        if numb > 0.0:
            pos_count += 1

    return pos_count;

measurements = [-2.0, 0.0, 3.5, 7.1]
pos_count = count_positive_measurements(measurements)

print(pos_count)
