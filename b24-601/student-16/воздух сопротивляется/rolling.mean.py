def rolling_mean(values: list[float], w: int) -> list[float]:
    if w <= 0:
        raise ValueError("Ширина окна w должна быть положительной")
    if w > len(values):
        return []

    filtered_values = []
    window_sum = sum(values[:w])
    filtered_values.append(window_sum / w)

    for i in range(w, len(values)):
        window_sum += values[i] - values[i - w]
        filtered_values.append(window_sum / w)

    return filtered_values


if __name__ == "__main__":
    data = [2, 4, 9, 3, 2]
    filtered_data = rolling_mean(data, 3)
    print(filtered_data)
