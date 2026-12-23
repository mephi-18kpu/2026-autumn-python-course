"""Анализ показаний датчика и сглаживание скользящим средним."""

# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports

#############################################

WINDOW_SIZES = (5, 21, 51)
PLOT_TIME_MIN = 0.0
PLOT_TIME_MAX = 2.0


def moving_average(values: np.ndarray, window_size: int) -> np.ndarray:
    """Посчитать скользящее среднее по полным окнам нечётного размера.

    Args:
        values: Непустой одномерный числовой массив.
        window_size: Нечётное целое число от 1 до len(values).

    Returns:
        Одномерный массив сглаженных значений длины len(values) - window_size + 1.

    Raises:
        ValueError: Если массив или размер окна не удовлетворяют требованиям.
    """
    arr = np.asarray(values, dtype=float)
    if arr.ndim != 1 or arr.size == 0:
        raise ValueError("Массив значений должен быть непустым и одномерным.")
    if not np.all(np.isfinite(arr)):
        raise ValueError("Массив значений должен содержать только конечные числа.")

    if isinstance(window_size, bool) or not isinstance(window_size, (int, np.integer)):
        raise ValueError("Размер окна должен быть целым числом.")
    window = int(window_size)
    if window < 1 or window > arr.size:
        raise ValueError(f"Размер окна должен быть в диапазоне от 1 до {arr.size}.")
    if window % 2 == 0:
        raise ValueError("Размер окна должен быть нечётным числом.")

    output_length = arr.size - window + 1
    smoothed = np.empty(output_length, dtype=float)
    for start_index in range(output_length):
        window_slice = arr[start_index : start_index + window]
        smoothed[start_index] = float(np.mean(window_slice))

    return smoothed


def load_series(path: Path) -> tuple[np.ndarray, np.ndarray]:
    """Загрузить двухстолбцовую числовую таблицу (время, значение)."""
    if not path.exists():
        raise FileNotFoundError(f"Файл данных не найден: {path}")

    data = np.loadtxt(path, encoding="utf-8", ndmin=2)
    if data.shape[0] == 0 or data.shape[1] != 2:
        raise ValueError(f"Ожидалась непустая таблица из 2 столбцов, получено {data.shape}.")

    time_values = data[:, 0]
    series_values = data[:, 1]
    return time_values, series_values


def main() -> None:
    """Выполнить загрузку, сглаживание, сохранение и сравнение с чистым сигналом."""
    lesson_directory = Path(__file__).resolve().parent
    data_directory = lesson_directory / "data"
    results_directory = lesson_directory / "results"
    results_directory.mkdir(parents=True, exist_ok=True)

    sensor_path = data_directory / "sensor_data.txt"
    clean_path = data_directory / "clean_signal.txt"

    # 1. Загрузка и проверка таблицы измерений
    sensor_data = np.loadtxt(sensor_path, encoding="utf-8", ndmin=2)
    if sensor_data.shape[0] == 0 or sensor_data.shape[1] != 2:
        raise ValueError(f"Некорректная форма таблицы измерений: {sensor_data.shape}")

    time_values = sensor_data[:, 0]
    sensor_values = sensor_data[:, 1]

    # 2. Шаг времени и частота измерений
    dt_values = np.diff(time_values)
    dt = float(np.mean(dt_values))
    if not np.allclose(dt_values, dt, rtol=1e-6, atol=1e-9):
        raise ValueError("Шаг времени в измерениях не постоянен.")
    sample_rate_hz = 1.0 / dt

    print(f"Количество измерений: {sensor_data.shape[0]}")
    print(f"Форма таблицы: {sensor_data.shape}")
    print(f"Время: от {time_values[0]:.6f} до {time_values[-1]:.6f} с")
    print(f"Шаг времени dt: {dt:.6f} с, частота: {sample_rate_hz:.2f} Гц")

    # 3–4. Скользящее среднее для окон 5, 21 и 51 и массивы времён по центрам окон
    smoothed_results: dict[int, tuple[np.ndarray, np.ndarray]] = {}
    for window in WINDOW_SIZES:
        smoothed = moving_average(sensor_values, window)
        half_window = (window - 1) // 2
        center_times = time_values[half_window : half_window + smoothed.size]
        smoothed_results[window] = (center_times, smoothed)

        # 6. Сохранение сглаженного сигнала в results/smoothed_<W>.txt
        output_path = results_directory / f"smoothed_{window}.txt"
        np.savetxt(
            output_path,
            np.column_stack((center_times, smoothed)),
            fmt="%.6f",
            delimiter="\t",
            header=f"Сглаженный сигнал (окно {window}, центры окон)\nВремя (с)\tЗначение (усл. ед.)",
            encoding="utf-8",
        )

    # 5. График на участке [0, 2] с с отдельной маской для каждой кривой
    fig, ax = plt.subplots(figsize=(10, 5))

    raw_mask = (time_values >= PLOT_TIME_MIN) & (time_values <= PLOT_TIME_MAX)
    ax.plot(
        time_values[raw_mask],
        sensor_values[raw_mask],
        label="Исходный сигнал",
        alpha=0.35,
        linewidth=1.0,
    )

    for window in WINDOW_SIZES:
        center_times, smoothed = smoothed_results[window]
        mask = (center_times >= PLOT_TIME_MIN) & (center_times <= PLOT_TIME_MAX)
        ax.plot(
            center_times[mask],
            smoothed[mask],
            label=f"Окно {window}",
            linewidth=1.6,
        )

    ax.set_title("Сглаживание измерений датчика (участок 0–2 с)")
    ax.set_xlabel("Время, с")
    ax.set_ylabel("Значение сигнала, усл. ед.")
    ax.set_xlim(PLOT_TIME_MIN, PLOT_TIME_MAX)
    ax.grid(True)
    ax.legend()
    plt.tight_layout()

    plot_path = results_directory / "smoothing.png"
    fig.savefig(plot_path, dpi=150)
    plt.close(fig)
    print(f"График сохранён: {plot_path}")

    # 7. Сравнение с clean_signal.txt на тех же временных позициях
    clean_times, clean_values = load_series(clean_path)
    if clean_times.shape != time_values.shape or not np.allclose(clean_times, time_values):
        raise ValueError("Временная сетка clean_signal.txt не совпадает с sensor_data.txt.")

    raw_diff = sensor_values - clean_values
    raw_rmse = float(np.sqrt(np.mean(raw_diff**2)))
    raw_mae = float(np.mean(np.abs(raw_diff)))
    print(f"Исходный сигнал vs clean: RMSE = {raw_rmse:.4f}, MAE = {raw_mae:.4f}")

    for window in WINDOW_SIZES:
        center_times, smoothed = smoothed_results[window]
        half_window = (window - 1) // 2
        clean_slice = clean_values[half_window : half_window + smoothed.size]
        diff = smoothed - clean_slice
        rmse = float(np.sqrt(np.mean(diff**2)))
        mae = float(np.mean(np.abs(diff)))
        print(f"Окно {window:2d} vs clean: RMSE = {rmse:.4f}, MAE = {mae:.4f}")


if __name__ == "__main__":
    main()
