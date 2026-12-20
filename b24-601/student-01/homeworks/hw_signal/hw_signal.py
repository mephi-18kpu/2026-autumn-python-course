from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

WINDOWS = (5, 21, 51)
PLOT_END = 2.0


def moving_average(values: np.ndarray, window: int) -> np.ndarray:
    values = np.asarray(values)
    if values.ndim != 1 or values.size == 0:
        raise ValueError("Нужен непустой одномерный массив.")
    if values.dtype.kind not in "iuf":
        raise ValueError("Массив должен быть числовым.")
    if isinstance(window, bool) or not isinstance(window, (int, np.integer)):
        raise ValueError("Размер окна должен быть целым числом.")
    if window % 2 == 0:
        raise ValueError("Размер окна должен быть нечётным.")
    if not 1 <= window <= values.size:
        raise ValueError(f"Размер окна должен быть от 1 до {values.size}.")

    return np.array([np.mean(values[i:i + window]) for i in range(values.size - window + 1)])


def load_table(path: Path) -> np.ndarray:
    data = np.loadtxt(path, encoding="utf-8", ndmin=2)
    if data.size == 0 or data.shape[1] != 2:
        raise ValueError(f"В файле {path.name} должна быть непустая таблица из двух столбцов.")
    steps = np.diff(data[:, 0])
    if np.any(steps <= 0) or not np.allclose(steps, steps[0], atol=1e-6):
        raise ValueError(f"В файле {path.name} время должно возрастать с постоянным шагом.")
    return data


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    results_dir = base_dir / "results"
    results_dir.mkdir(exist_ok=True)

    data = load_table(base_dir / "data" / "sensor_data.txt")
    clean = load_table(base_dir / "data" / "clean_signal.txt")
    t, x = data[:, 0], data[:, 1]
    clean_x = clean[:, 1]

    dt = t[1] - t[0]
    print(f"Количество измерений: {t.size}")
    print(f"Форма таблицы: {data.shape}")
    print(f"Время: от {t[0]:g} с до {t[-1]:g} с")
    print(f"Шаг времени: {dt:g} с, частота измерений: {1 / dt:g} Гц")

    fig, ax = plt.subplots(figsize=(12, 6))
    mask = t <= PLOT_END
    ax.plot(t[mask], x[mask], color="gray", alpha=0.4, label="Исходный сигнал")

    report = [
        f"{'Окно':>6}{'Остаточный шум':>18}{'Искажение сигнала':>20}{'Общий RMSE':>14}{'Макс. сглаж.':>14}{'Макс. чистый':>14}",
    ]
    raw_rmse = np.sqrt(np.mean((x - clean_x) ** 2))
    report.append(f"{'без':>6}{'':>18}{'':>20}{raw_rmse:>14.3f}{x.max():>14.3f}{clean_x.max():>14.3f}")

    rows = []
    for w in WINDOWS:
        smooth = moving_average(x, w)
        h = (w - 1) // 2
        t_c = t[h:h + smooth.size]

        curve_mask = t_c <= PLOT_END
        ax.plot(t_c[curve_mask], smooth[curve_mask], label=f"Окно {w}")

        np.savetxt(
            results_dir / f"smoothed_{w}.txt",
            np.column_stack((t_c, smooth)),
            fmt="%.6f",
            delimiter="\t",
            header=f"Время (с)\tСглаженное значение, окно {w} (усл. ед.)",
            encoding="utf-8",
        )

        clean_c = clean_x[h:h + smooth.size]
        clean_smooth = moving_average(clean_x, w)
        noise_left = np.std(smooth - clean_smooth)
        distortion = np.sqrt(np.mean((clean_smooth - clean_c) ** 2))
        rmse = np.sqrt(np.mean((smooth - clean_c) ** 2))
        report.append(f"{w:>6}{noise_left:>18.3f}{distortion:>20.3f}{rmse:>14.3f}{smooth.max():>14.3f}{clean_c.max():>14.3f}")
        rows.append((w, noise_left, distortion, rmse, smooth.max()))

    ax.set_xlabel("Время, с")
    ax.set_ylabel("Показание датчика, усл. ед.")
    ax.set_title("Скользящее среднее с окнами 5, 21 и 51")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    fig.savefig(results_dir / "smoothing.png", dpi=150)
    plt.close(fig)

    (w1, noise1, dist1, rmse1, peak1), (w2, noise2, dist2, rmse2, peak2), (w3, noise3, dist3, rmse3, peak3) = rows
    best = min(rows, key=lambda r: r[3])
    conclusion = [
        "",
        "Вывод:",
        f"- Окно {w1}: шум заметнее всего, остаётся {noise1:.2f} из исходных {raw_rmse:.2f}. "
        f"Форма сигнала почти не искажена (искажение {dist1:.2f}), но пики завышены ({peak1:.2f} против {clean_x.max():.2f} у чистого сигнала) из-за шумовых выбросов.",
        f"- Окно {w2}: шума заметно меньше ({noise2:.2f}), но уже ослаблены быстрые колебания 20 и 35 Гц, искажение {dist2:.2f}. Пики ниже, чем у чистого сигнала ({peak2:.2f} против {clean_x.max():.2f}).",
        f"- Окно {w3}: шум почти убран ({noise3:.2f}), но быстрые колебания потеряны, искажение {dist3:.2f}. Пики срезаны примерно вдвое ({peak3:.2f} против {clean_x.max():.2f}), форма сглажена.",
        f"- Общая ошибка у окна {w3} ({rmse3:.2f}) не лучше, чем у несглаженных данных ({raw_rmse:.2f}): шум убрали, но столько же потеряли в самом сигнале.",
        f"- По общей ошибке лучше всего окно {best[0]} ({best[3]:.2f}). Универсального лучшего окна нет, выбор зависит от того, какие колебания нужно сохранить.",
    ]

    report_text = "\n".join(["Сравнение с чистым сигналом:"] + report + conclusion)
    (results_dir / "comparison.txt").write_text(report_text, encoding="utf-8")
    print("\n" + report_text)


if __name__ == "__main__":
    main()
