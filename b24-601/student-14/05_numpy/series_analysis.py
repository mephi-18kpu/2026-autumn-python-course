from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

base = Path(__file__).resolve().parent
results = base / "results"
results.mkdir(exist_ok=True)
means = {}
deviations = {}
report = []
fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")

for path in sorted((base / "data" / "series").iterdir()):
    if not path.is_file() or path.suffix != ".txt":
        continue
    values = np.loadtxt(path, ndmin=1)
    mean = values.mean()
    std = values.std()
    means[path.name] = mean
    deviations[path.name] = std
    report.append(
        f"{path.name}: количество {values.size}, минимум {values.min()}, "
        f"максимум {values.max()}, среднее {mean:.6f}, "
        f"стандартное отклонение {std:.6f}, выше среднего {np.sum(values > mean)}"
    )
    ax.plot(np.arange(values.size), values, marker=".", label=path.name)

report.append(f"Наибольшее среднее: {max(means, key=means.get)}")
report.append(f"Наименьшее стандартное отклонение: {min(deviations, key=deviations.get)}")
(results / "series_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
ax.set(title="Серии измерений", xlabel="Индекс", ylabel="Значение")
ax.grid(alpha=0.3)
ax.legend()
fig.savefig(results / "series.png", dpi=150)
plt.close(fig)
