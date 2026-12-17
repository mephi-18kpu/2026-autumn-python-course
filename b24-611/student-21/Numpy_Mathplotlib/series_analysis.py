from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

data_dir = Path("data/series")
results_dir = Path("results")
results_dir.mkdir(parents=True, exist_ok=True)

files = sorted(
    p for p in data_dir.iterdir() if p.is_file() and p.suffix == ".txt"
)

report_lines = []
series_data = []
means = []

for path in files:
    values = np.loadtxt(path)
    count = len(values)
    minimum = np.min(values)
    maximum = np.max(values)
    mean = np.mean(values)
    std = np.std(values)
    above_mean = int(np.sum(values > mean))

    means.append(mean)
    series_data.append((path.name, values))

    report_lines.append(
        f"{path.name}: count={count}, min={minimum}, max={maximum}, "
        f"mean={mean}, std={std}, above_mean={above_mean}"
    )

max_mean_idx = int(np.argmax(means))
min_std_idx = int(np.argmin([np.std(values) for _, values in series_data]))

report_lines.append("")
report_lines.append(f"Наибольшее среднее: {series_data[max_mean_idx][0]}")
report_lines.append(f"Наименьшее стандартное отклонение: {series_data[min_std_idx][0]}")

report_path = results_dir / "series_report.txt"
report_path.write_text("\n".join(report_lines), encoding="utf-8")

fig, ax = plt.subplots()
for name, values in series_data:
    x = np.arange(len(values))
    ax.plot(x, values, label=name)

ax.set_xlabel("Индекс элемента")
ax.set_ylabel("Значение")
ax.set_title("Сравнение серий измерений")
ax.grid(True)
ax.legend()

fig.savefig(results_dir / "series.png")
plt.close(fig)
