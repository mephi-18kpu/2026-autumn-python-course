from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

base = Path(__file__).resolve().parent
results = base / "results"
output = results / "angles"
output.mkdir(parents=True, exist_ok=True)
grid = np.linspace(0, 180, 721)
counts = {}
report = []

for path in sorted((base / "data" / "angles").iterdir()):
    if not path.is_file() or path.suffix != ".txt":
        continue
    degrees = np.loadtxt(path, ndmin=1)
    radians = np.deg2rad(degrees)
    sine = np.sin(radians)
    cosine = np.cos(radians)
    np.savetxt(output / f"{path.stem}_sin.txt", sine)
    np.savetxt(output / f"{path.stem}_cos.txt", cosine)
    counts[path.name] = np.sum(sine > 0.6)
    report.append(f"{path.name}: максимум {degrees.max()}°, sin > 0.6 для {counts[path.name]} углов")

    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    ax.plot(grid, np.sin(np.deg2rad(grid)), color="tab:blue", label="Синус")
    ax.plot(grid, np.cos(np.deg2rad(grid)), color="tab:orange", label="Косинус")
    ax.scatter(degrees, sine, color="tab:blue", label="Синус по файлу", zorder=3)
    ax.scatter(degrees, cosine, color="tab:orange", marker="x", label="Косинус по файлу", zorder=3)
    ax.set(title=path.name, xlabel="Угол, °", ylabel="Значение функции")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2)
    fig.savefig(output / f"{path.stem}.png", dpi=150)
    plt.close(fig)

report.append(f"Больше всего углов с sin > 0.6: {max(counts, key=counts.get)}")
(results / "angles_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
