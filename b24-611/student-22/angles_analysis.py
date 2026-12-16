"""Синус и косинус для наборов углов из каталога data/angles."""

# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports

#############################################


lesson_directory = Path(__file__).resolve().parent
angles_directory = lesson_directory.parents[1] / "code-examples" / "NumPy и Matplotlib" / "data" / "angles"
results_directory = lesson_directory / "results"
angles_output_directory = results_directory / "angles"
angles_output_directory.mkdir(parents=True, exist_ok=True)

SIN_THRESHOLD = 0.6

# Плотная сетка для гладких кривых (градусы).
curve_angles = np.linspace(0, 180, 181)
curve_radians = np.deg2rad(curve_angles)

angle_files = sorted(
    (path for path in angles_directory.iterdir() if path.is_file() and path.suffix == ".txt"),
    key=lambda path: path.name,
)

report_rows = []  # (имя файла, максимальный угол, число sin > 0.6)
for path in angle_files:
    angles = np.loadtxt(path, ndmin=1)  # градусы
    radians = np.deg2rad(angles)        # sin/cos принимают только радианы
    sines = np.sin(radians)
    cosines = np.cos(radians)

    # 2. Сохранение значений функций.
    np.savetxt(angles_output_directory / f"{path.stem}_sin.txt", sines, fmt="%.6f")
    np.savetxt(angles_output_directory / f"{path.stem}_cos.txt", cosines, fmt="%.6f")

    # 3. Статистика для отчёта (строго больше порога).
    report_rows.append((path.name, np.max(angles), int(np.sum(sines > SIN_THRESHOLD))))

    # 4. Отдельная фигура на каждый файл.
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(curve_angles, np.sin(curve_radians), label="sin (кривая)", color="tab:blue")
    ax.plot(curve_angles, np.cos(curve_radians), label="cos (кривая)", color="tab:orange")
    ax.scatter(angles, sines, label="sin (точки файла)", color="tab:red", zorder=3)
    ax.scatter(angles, cosines, label="cos (точки файла)", color="tab:green", zorder=3)
    ax.set_xlabel("Угол, градусы")
    ax.set_ylabel("Значение функции")
    ax.set_title(f"Набор углов: {path.name}")
    ax.grid(True)
    ax.legend()
    fig.savefig(angles_output_directory / f"{path.stem}.png", dpi=150)
    plt.close(fig)  # освобождаем память: в цикле фигуры иначе копятся

# 3. Отчёт. max() при равенстве возвращает первый элемент, то есть первый по имени файла.
best_name = max(report_rows, key=lambda row: row[2])[0]
lines = [
    f"{name}: максимальный угол = {max_angle:g}, значений sin > {SIN_THRESHOLD}: {count}"
    for name, max_angle, count in report_rows
]
lines.append("")
lines.append(f"Больше всего значений sin > {SIN_THRESHOLD}: {best_name}")
(results_directory / "angles_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
