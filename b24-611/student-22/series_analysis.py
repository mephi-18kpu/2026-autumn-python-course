"""Сравнение серий измерений из каталога data/series."""

# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports

#############################################


lesson_directory = Path(__file__).resolve().parent
series_directory = lesson_directory.parents[1] / "code-examples" / "NumPy и Matplotlib" / "data" / "series"
output_directory = lesson_directory / "results"
output_directory.mkdir(exist_ok=True)

# 1. Только обычные .txt-файлы (README.md отсекается по суффиксу), порядок по имени.
series_files = sorted(
    (path for path in series_directory.iterdir() if path.is_file() and path.suffix == ".txt"),
    key=lambda path: path.name,
)

# 2. Статистика по каждой серии.
series_data = {}
statistics = {}
for path in series_files:
    # ndmin=1: файл из одного числа иначе вернул бы 0-мерный массив без len().
    values = np.loadtxt(path, ndmin=1)
    mean = np.mean(values)
    series_data[path.name] = values
    statistics[path.name] = {
        "count": values.size,
        "min": np.min(values),
        "max": np.max(values),
        "mean": mean,
        "std": np.std(values),  # ddof=0, как в конспекте
        "above_mean": int(np.sum(values > mean)),
    }

# 3. Экстремумы и отчёт.
best_mean_name = max(statistics, key=lambda name: statistics[name]["mean"])
min_std_name = min(statistics, key=lambda name: statistics[name]["std"])

lines = []
for name, stat in statistics.items():
    lines.append(
        f"{name}: n={stat['count']}, min={stat['min']:.4f}, max={stat['max']:.4f}, "
        f"mean={stat['mean']:.4f}, std={stat['std']:.4f}, выше среднего: {stat['above_mean']}"
    )
lines.append("")
lines.append(f"Наибольшее среднее: {best_mean_name} ({statistics[best_mean_name]['mean']:.4f})")
lines.append(f"Наименьшее стандартное отклонение: {min_std_name} ({statistics[min_std_name]['std']:.4f})")

# write_text открывает файл в режиме "w": при повторном запуске старый отчёт перезаписывается.
(output_directory / "series_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

# 4. Общий график.
fig, ax = plt.subplots(figsize=(9, 5))
for name, values in series_data.items():
    indices = np.arange(values.size)  # своя длина индексов для каждой серии
    ax.plot(indices, values, label=name)
ax.set_xlabel("Индекс элемента")
ax.set_ylabel("Значение")
ax.set_title("Серии измерений")
ax.grid(True)
ax.legend()
fig.savefig(output_directory / "series.png", dpi=150)
plt.show()
