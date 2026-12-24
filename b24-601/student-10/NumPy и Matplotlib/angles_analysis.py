# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np


base_dir = Path(__file__).resolve().parent
folder = base_dir / "data" / "angles"
results = base_dir / "results"
output = results / "angles"
output.mkdir(parents=True, exist_ok=True)

grid = np.linspace(0, 180, 501)
grid_rad = np.deg2rad(grid)
max_count = -1

with (results / "angles_report.txt").open("w", encoding="utf-8") as report:
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.suffix != ".txt":
            continue
        if not path.read_text(encoding="utf-8").strip():
            print(f"{path.name}: нет данных", file=report)
            continue

        degrees = np.loadtxt(path, ndmin=1)
        radians = np.deg2rad(degrees)
        sine = np.sin(radians)
        cosine = np.cos(radians)
        np.savetxt(output / f"{path.stem}_sin.txt", sine)
        np.savetxt(output / f"{path.stem}_cos.txt", cosine)

        count = np.sum(sine > 0.6)
        print(f"{path.name}: максимальный угол {degrees.max():g}°, sin > 0.6: {count}", file=report)
        if count > max_count:
            max_count = count
            best_file = path.name

        fig, ax = plt.subplots()
        ax.plot(grid, np.sin(grid_rad), label="sin", color="tab:blue")
        ax.plot(grid, np.cos(grid_rad), label="cos", color="tab:orange")
        ax.scatter(degrees, sine, color="tab:blue")
        ax.scatter(degrees, cosine, color="tab:orange")
        ax.set_title(path.name)
        ax.set_xlabel("Угол, градусы")
        ax.set_ylabel("Значение функции")
        ax.grid()
        ax.legend()
        fig.tight_layout()
        fig.savefig(output / f"{path.stem}.png")
        plt.close(fig)

    if max_count >= 0:
        print(f"Больше всего значений sin > 0.6: {best_file} ({max_count})", file=report)
