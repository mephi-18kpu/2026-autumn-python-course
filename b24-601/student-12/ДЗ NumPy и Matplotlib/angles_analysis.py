from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

base = Path(__file__).resolve().parent
data = base / "data" / "angles"
results = base / "results"
output = results / "angles"
output.mkdir(parents=True, exist_ok=True)

# Для плавных линий используем шаг в половину градуса.
grid = np.linspace(0, 180, 361)
grid_rad = np.deg2rad(grid)
counts = {}
report = []

for path in sorted(data.iterdir()):
    if not path.is_file() or path.suffix != ".txt":
        continue

    degrees = np.loadtxt(path, ndmin=1)
    if degrees.size == 0:
        continue

    # На графике оставляю градусы, а для sin и cos нужны радианы.
    radians = np.deg2rad(degrees)
    sines = np.sin(radians)
    cosines = np.cos(radians)
    np.savetxt(output / f"{path.stem}_sin.txt", sines)
    np.savetxt(output / f"{path.stem}_cos.txt", cosines)

    # Если синус ровно 0.6, его не считаю.
    count = np.count_nonzero(sines > 0.6)
    counts[path.name] = count
    report.append(f"{path.name} — максимальный угол: {degrees.max():g}°, синус > 0.6: {count}")

    fig, ax = plt.subplots()
    ax.plot(grid, np.sin(grid_rad), color="blue", label="Синус")
    ax.plot(grid, np.cos(grid_rad), color="darkorange", label="Косинус")
    # Точками отмечаю только углы из файла.
    ax.scatter(degrees, sines, color="blue", zorder=3)
    ax.scatter(degrees, cosines, color="darkorange", marker="s", zorder=3)
    ax.set_title(f"Синус и косинус для углов из {path.name}")
    ax.set_xlabel("Угол в градусах")
    ax.set_ylabel("Значение функции")
    ax.grid()
    ax.legend()
    fig.tight_layout()
    fig.savefig(output / f"{path.stem}.png", dpi=150)
    plt.close(fig)

if counts:
    best = max(counts, key=counts.get)
    report.append(f"Больше всего значений синуса выше 0.6 в {best} ({counts[best]})")

(results / "angles_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
