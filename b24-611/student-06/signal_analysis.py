from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

DATA_DIR = Path("data")
RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True)

def load_two_columns(path):
    data = np.loadtxt(path)
    if data.ndim != 2 or data.shape[1] != 2:
        raise ValueError(f"{path}: ожидалась таблица из 2 столбцов, получена форма {data.shape}")
    t, y = data[:, 0], data[:, 1]
    if t.size == 0:
        raise ValueError(f"{path}: файл пуст")
    return t, y


def moving_average(signal, window):
    signal = np.asarray(signal)
    if signal.ndim != 1 or signal.size == 0:
        raise ValueError("Ожидается непустой одномерный числовой массив")
    if not np.issubdtype(signal.dtype, np.number):
        raise TypeError(f"Массив должен быть числовым, получен {signal.dtype}")
    if isinstance(window, bool) or not isinstance(window, (int, np.integer)):
        raise TypeError(f"Размер окна должен быть целым числом, получен {window!r}")
    if window % 2 == 0:
        raise ValueError(f"Размер окна должен быть нечётным, получено {window}")
    if not 1 <= window <= signal.size:
        raise ValueError(
            f"Размер окна {window} вне допустимого диапазона: от 1 до {signal.size}"
        )
    half = window // 2
    smoothed = np.empty(signal.size - window + 1)
    for start in range(signal.size - window + 1):
        smoothed[start] = np.mean(signal[start:start + window])
    return smoothed


t, y = load_two_columns(DATA_DIR / "sensor_data.txt")
print(f"Количество измерений: {t.size}")
print(f"Форма таблицы: ({t.size}, 2)")
print(f"Начальное время: {t[0]:.3f} с, конечное время: {t[-1]:.3f} с")


dt = np.median(np.diff(t))
rate = 1.0 / dt
print(f"Шаг времени: {dt * 1000:.1f} мс, измерений в секунду: {rate:.0f}")


windows = [5, 21, 51]
smoothed = {}
center_times = {}
for w in windows:
    sm = moving_average(y, w)
    half = w // 2
    smoothed[w] = sm
    center_times[w] = t[half:half + sm.size]
    print(f"Окно {w}: {sm.size} точек, время от {center_times[w][0]:.3f} до {center_times[w][-1]:.3f} с")


fig, ax = plt.subplots(figsize=(10, 5))
mask_src = (t >= 0.0) & (t <= 2.0)
ax.plot(t[mask_src], y[mask_src], color="tab:blue", alpha=0.35, lw=0.8,
        label="Исходный сигнал")
for w, color in zip(windows, ["tab:green", "tab:orange", "tab:red"]):
    mask = (center_times[w] >= 0.0) & (center_times[w] <= 2.0)
    ax.plot(center_times[w][mask], smoothed[w][mask],
            color=color, lw=1.8, label=f"Окно {w}")
ax.set_xlabel("Время, с")
ax.set_ylabel("Показание датчика")
ax.set_title("Скользящее среднее сигнала датчика (участок 0–2 с)")
ax.grid(True)
ax.legend()
fig.savefig(RESULTS_DIR / "smoothing.png", dpi=150, bbox_inches="tight")

for wind in windows:
    np.savetxt(RESULTS_DIR / f"smoothed_{wind}.txt",
               np.column_stack([center_times[wind], smoothed[wind]]),
               header="time_s value", comments="")


t_clean, y_clean = load_two_columns(DATA_DIR / "clean_signal.txt")
print("\nСравнение с clean_signal.txt на одних и тех же временных позициях:")
for w in windows:
    ref = np.interp(center_times[w], t_clean, y_clean)
    err = np.abs(smoothed[w] - ref)
    print(f"Окно {w:2d}: MAE = {err.mean():.4f}, max |ошибка| = {err.max():.4f}")


peak_idx = np.argmax(y_clean)
peak_time, peak_val = t_clean[peak_idx], y_clean[peak_idx]
print(f"\nСамый высокий пик чистого сигнала: {peak_val:.2f} при t = {peak_time:.3f} с")
for w in windows:
    near = np.abs(center_times[w] - peak_time) <= 0.05
    sm = smoothed[w][near]
    print(f"Окно {w:2d}: макс. значение рядом с пиком = {sm.max():.2f} "
          f"(потеря высоты {100 * (1 - sm.max() / peak_val):.0f}%)")
