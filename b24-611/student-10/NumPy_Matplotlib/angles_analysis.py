
"""Вычисление синуса и косинуса для наборов углов из файлов."""

# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports

#############################################

lesson_directory = Path(__file__).resolve().parent
angles_directory = lesson_directory / "data" / "angles"
results_directory = lesson_directory / "results"
angles_results_directory = results_directory / "angles"
angles_results_directory.mkdir(parents=True, exist_ok=True)

txt_files = []
for item in angles_directory.iterdir():
    if item.is_file() and item.suffix == ".txt":
        txt_files.append(item)

txt_files.sort()

grid_angles = np.linspace(0, 180, 181)
grid_radians = np.deg2rad(grid_angles)
grid_sin = np.sin(grid_radians)
grid_cos = np.cos(grid_radians)

report_lines = []
top_file = ""
top_count = -1

for file_path in txt_files:
    angles = np.loadtxt(file_path)
    radians = np.deg2rad(angles)
    sin_values = np.sin(radians)
    cos_values = np.cos(radians)

    sin_path = angles_results_directory / f"{file_path.stem}_sin.txt"
    cos_path = angles_results_directory / f"{file_path.stem}_cos.txt"
    np.savetxt(sin_path, sin_values, fmt="%.6f")
    np.savetxt(cos_path, cos_values, fmt="%.6f")

    max_angle = np.max(angles)
    high_sin_count = sin_values[sin_values > 0.6].size

    report_lines.append(
        f"{file_path.name}: макс. угол={max_angle:.1f}, "
        f"значений sin > 0.6: {high_sin_count}"
    )

    if high_sin_count > top_count:
        top_count = high_sin_count
        top_file = file_path.name

report_lines.append("")
report_lines.append(
    f"Наибольшее число значений sin > 0.6: {top_file} ({top_count})"
)

report_path = results_directory / "angles_report.txt"
report_path.write_text("\n".join(report_lines), encoding="utf-8")

for file_path in txt_files:
    angles = np.loadtxt(file_path)
    radians = np.deg2rad(angles)
    sin_values = np.sin(radians)
    cos_values = np.cos(radians)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(grid_angles, grid_sin, label="Синус", color="tab:blue")
    ax.plot(grid_angles, grid_cos, label="Косинус", color="tab:orange")
    ax.scatter(angles, sin_values, label="Точки sin", color="tab:blue")
    ax.scatter(angles, cos_values, label="Точки cos", color="tab:orange")

    ax.set_xlabel("Угол, градусы")
    ax.set_ylabel("Значение функции")
    ax.set_title(f"Тригонометрические функции: {file_path.name}")
    ax.grid(True)
    ax.legend()

    fig.savefig(angles_results_directory / f"{file_path.stem}.png", dpi=150)
    plt.close(fig)
