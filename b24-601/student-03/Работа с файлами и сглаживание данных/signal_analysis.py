from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


def moving_average(signal, window):
    signal = np.asarray(signal)

    if signal.ndim != 1 or signal.size == 0:
        raise ValueError("Сигнал должен быть непустым одномерным массивом.")
    if not np.issubdtype(signal.dtype, np.number):
        raise ValueError("Сигнал должен содержать числа.")
    if isinstance(window, (bool, np.bool_)) or not isinstance(window, (int, np.integer)):
        raise ValueError("Размер окна должен быть целым числом.")
    if window < 1 or window > len(signal) or window % 2 == 0:
        raise ValueError("Размер окна должен быть нечётным и от 1 до длины сигнала.")

    result = []
    for i in range(len(signal) - window + 1):
        segment = signal[i:i + window]
        average = np.mean(segment)
        result.append(average)

    return np.array(result)


def read_table(path):
    data = np.loadtxt(path, encoding="utf-8", ndmin=2)
    if data.shape[0] < 2 or data.shape[1] != 2:
        raise ValueError(f"{path.name}: нужны два столбца и не менее двух строк.")
    if not np.all(np.isfinite(data)):
        raise ValueError(f"{path.name}: обнаружены недопустимые числовые значения.")

    time = data[:, 0]
    steps = np.diff(time)
    if np.any(steps <= 0):
        raise ValueError(f"{path.name}: время должно строго возрастать.")
    if not np.allclose(steps, steps[0], rtol=1e-5, atol=1e-10):
        raise ValueError(f"{path.name}: шаг измерений не является постоянным.")
    return data


def main():
    directory = Path(__file__).resolve().parent
    data = read_table(directory / "data" / "sensor_data.txt")
    time = data[:, 0]
    signal = data[:, 1]

    dt = time[1] - time[0]
    frequency = 1 / dt
    print("Размер таблицы:", data.shape)
    print("Количество измерений:", len(time))
    print("Начальное время:", time[0], "с")
    print("Конечное время:", time[-1], "с")
    print("Шаг времени:", dt, "с")
    print("Частота измерений:", frequency, "Гц")

    clean_data = read_table(directory / "data" / "clean_signal.txt")
    clean_time = clean_data[:, 0]
    clean_signal = clean_data[:, 1]
    if clean_time.shape != time.shape or not np.allclose(
        clean_time, time, rtol=0, atol=1e-9
    ):
        raise ValueError("Временные отсчёты измеренного и чистого сигналов не совпадают.")

    windows = [5, 21, 51]
    output_directory = directory / "results"
    output_directory.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 6))

    mask = (time >= 0) & (time <= 2)
    plt.plot(time[mask], signal[mask], label="Исходный сигнал", alpha=0.35)

    for window in windows:
        smoothed = moving_average(signal, window)

        half = (window - 1) // 2
        stop = half + len(smoothed)
        smooth_time = time[half:stop]

        smooth_mask = (smooth_time >= 0) & (smooth_time <= 2)
        plt.plot(smooth_time[smooth_mask], smoothed[smooth_mask],
                 label=f"Окно {window}")

        output_data = np.column_stack((smooth_time, smoothed))
        np.savetxt(output_directory / f"smoothed_{window}.txt",
                   output_data, fmt="%.6f", delimiter="\t",
                   header="Время (с)\tПоказание датчика (усл. ед.)",
                   encoding="utf-8")

        # Сравнение на совпадающих временных отсчётах.
        reference = clean_signal[half:stop]
        raw_aligned = signal[half:stop]
        rmse = np.sqrt(np.mean((smoothed - reference) ** 2))
        raw_rmse = np.sqrt(np.mean((raw_aligned - reference) ** 2))
        print(f"\nОкно {window}: {len(smoothed)} измерений")
        print(f"RMSE исходного сигнала: {raw_rmse:.6f}")
        print(f"RMSE сглаженного сигнала: {rmse:.6f}")
        print(f"Максимум сглаженного: {np.max(smoothed):.6f}")
        print(f"Максимум чистого: {np.max(reference):.6f}")
        print(f"Минимум сглаженного: {np.min(smoothed):.6f}")
        print(f"Минимум чистого: {np.min(reference):.6f}")

    plt.xlabel("Время, с")
    plt.ylabel("Показание датчика, усл. ед.")
    plt.title("Сглаживание сигнала скользящим средним")
    plt.xlim(0, 2)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_directory / "smoothing.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    main()
