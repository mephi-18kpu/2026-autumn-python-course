from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

base = Path(__file__).resolve().parent
data = base / "data" / "series"
results = base / "results"
results.mkdir(exist_ok=True)

means = {}
deviations = {}
report = []
fig, ax = plt.subplots()

for path in sorted(data.iterdir()):
    if not path.is_file() or path.suffix != ".txt":
        continue

    # ndmin=1 сохраняет массив даже при одном измерении.
    values = np.loadtxt(path, ndmin=1)
    if values.size == 0:
        continue

    mean = np.mean(values)
    std = np.std(values)
    means[path.name] = mean
    deviations[path.name] = std
    above = np.count_nonzero(values > mean)

    report.append(
        f"{path.name} — значений: {values.size}, минимум: {values.min():g}, "
        f"максимум: {values.max():g}, среднее: {mean:.3f}, "
        f"стандартное отклонение: {std:.3f}, выше среднего: {above}"
    )
    # У каждой серии своя длина, поэтому индексы создаю внутри цикла.
    indices = np.arange(values.size)
    ax.plot(indices, values, marker="o", label=path.name)

if means:
    # Сравниваю средние, но max вернёт имя файла.
    highest = max(means, key=means.get)
    lowest = min(deviations, key=deviations.get)
    report.append(f"Наибольшее среднее у {highest} ({means[highest]:.3f})")
    report.append(f"Наименьшее стандартное отклонение у {lowest} ({deviations[lowest]:.3f})")

(results / "series_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")

ax.set_title("Сравнение серий измерений")
ax.set_xlabel("Индекс элемента")
ax.set_ylabel("Значение")
ax.grid()
ax.legend()
fig.tight_layout()
fig.savefig(results / "series.png", dpi=150)
plt.close(fig)
