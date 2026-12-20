from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main():
    root = Path(__file__).resolve().parent
    folder = root / "data" / "series"
    output = root / "results"
    output.mkdir(exist_ok=True)
    averages = {}
    deviations = {}
    fig, ax = plt.subplots(figsize=(8, 5))

    with (output / "series_report.txt").open("w", encoding="utf-8") as report:
        for path in sorted(folder.iterdir()):
            if not path.is_file() or path.suffix != ".txt":
                continue
            data = np.loadtxt(path, ndmin=1)
            if not data.size:
                continue

            name = path.name
            averages[name] = data.mean()
            deviations[name] = data.std()
            higher = data[data > averages[name]]
            print(name, file=report)
            print(f"Число значений: {len(data)}", file=report)
            print(f"Минимум: {data.min():g}, максимум: {data.max():g}", file=report)
            print(f"Среднее: {averages[name]:.4f}", file=report)
            print(f"Стандартное отклонение: {deviations[name]:.4f}", file=report)
            print(f"Выше среднего: {len(higher)}\n", file=report)

            x = np.arange(len(data))
            ax.plot(x, data, ".-", label=name)

        if averages:
            print("Наибольшее среднее:", max(averages, key=averages.get), file=report)
            print("Минимальное отклонение:", min(deviations, key=deviations.get), file=report)

    ax.set(title="Серии измерений", xlabel="Индекс", ylabel="Значение")
    ax.grid(alpha=0.4)
    ax.legend()
    fig.savefig(output / "series.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
