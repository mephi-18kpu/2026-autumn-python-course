# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np


base_dir = Path(__file__).resolve().parent
folder = base_dir / "data" / "series"
results = base_dir / "results"
results.mkdir(exist_ok=True)

fig, ax = plt.subplots()
means = {}
deviations = {}

with (results / "series_report.txt").open("w", encoding="utf-8") as report:
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.suffix != ".txt":
            continue
        if not path.read_text(encoding="utf-8").strip():
            print(f"{path.name}: нет данных", file=report)
            continue

        values = np.loadtxt(path, ndmin=1)
        mean = np.mean(values)
        std = np.std(values)
        above = np.sum(values > mean)
        means[path.name] = mean
        deviations[path.name] = std
        print(f"{path.name}: количество {values.size}, минимум {values.min()}, "
              f"максимум {values.max()}, среднее {mean:.6g}, "
              f"стандартное отклонение {std:.6g}, выше среднего {above}", file=report)

        indices = np.arange(values.size)
        ax.plot(indices, values, marker="o", label=path.name)

    if means:
        best = max(means, key=means.get)
        smallest = min(deviations, key=deviations.get)
        print(f"Наибольшее среднее: {best} ({means[best]:.6g})", file=report)
        print(f"Наименьшее отклонение: {smallest} ({deviations[smallest]:.6g})", file=report)
        ax.legend()

ax.set_title("Сравнение серий измерений")
ax.set_xlabel("Индекс элемента")
ax.set_ylabel("Значение")
ax.grid()
fig.tight_layout()
fig.savefig(results / "series.png")
plt.close(fig)
