"""Сравнение серий измерений из текстовых файлов."""

# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports

#############################################

lesson_directory = Path(__file__).resolve().parent
series_directory = lesson_directory / "data" / "series"
results_directory = lesson_directory / "results"
results_directory.mkdir(exist_ok=True)

txt_files = []
for item in series_directory.iterdir():
    if item.is_file() and item.suffix == ".txt":
        txt_files.append(item)

txt_files.sort()

report_lines = []
best_mean_file = ""
best_mean_value = None
min_std_file = ""
min_std_value = None

fig, ax = plt.subplots(figsize=(8, 4))

for file_path in txt_files:
    values = np.loadtxt(file_path)

    count = values.size
    min_val = np.min(values)
    max_val = np.max(values)
    mean_val = np.mean(values)
    std_val = np.std(values)
    above_mean = values[values > mean_val].size

    report_lines.append(
        f"{file_path.name}: количество={count}, мин={min_val:.3f}, "
        f"макс={max_val:.3f}, среднее={mean_val:.3f}, "
        f"стд={std_val:.3f}, выше среднего={above_mean}"
    )

    if best_mean_value is None or mean_val > best_mean_value:
        best_mean_value = mean_val
        best_mean_file = file_path.name

    if min_std_value is None or std_val < min_std_value:
        min_std_value = std_val
        min_std_file = file_path.name

    indices = np.arange(count)
    ax.plot(indices, values, label=file_path.name)

report_lines.append("")
report_lines.append(
    f"Наибольшее среднее: {best_mean_file} ({best_mean_value:.3f})"
)
report_lines.append(
    f"Наименьшее стандартное отклонение: {min_std_file} ({min_std_value:.3f})"
)

report_path = results_directory / "series_report.txt"
report_path.write_text("\n".join(report_lines), encoding="utf-8")

ax.set_xlabel("Индекс элемента")
ax.set_ylabel("Значение")
ax.set_title("Сравнение серий измерений")
ax.grid(True)
ax.legend()

fig.savefig(results_directory / "series.png", dpi=150)
plt.close(fig)

