from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def save_graph(path, angles, sine, cosine):
    x = np.linspace(0, 180, 721)
    t = np.radians(x)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(x, np.sin(t), color="teal", label="Синус")
    ax.plot(x, np.cos(t), color="purple", label="Косинус")
    ax.scatter(angles, sine, color="teal", zorder=3)
    ax.scatter(angles, cosine, color="purple", marker="^", zorder=3)
    ax.set(title=path.stem, xlabel="Угол (°)", ylabel="Значение функции")
    ax.set_xticks(np.arange(0, 181, 30))
    ax.legend()
    ax.grid(alpha=0.4)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main():
    root = Path(__file__).resolve().parent
    folder = root / "data" / "angles"
    output = root / "results" / "angles"
    output.mkdir(parents=True, exist_ok=True)
    counts = {}

    with (output.parent / "angles_report.txt").open("w", encoding="utf-8") as report:
        for path in sorted(folder.iterdir()):
            if not path.is_file() or path.suffix != ".txt":
                continue
            angles = np.loadtxt(path, ndmin=1)
            if not angles.size:
                continue
            t = np.radians(angles)
            sine = np.sin(t)
            cosine = np.cos(t)
            np.savetxt(output / f"{path.stem}_sin.txt", sine)
            np.savetxt(output / f"{path.stem}_cos.txt", cosine)
            save_graph(output / f"{path.stem}.png", angles, sine, cosine)

            count = int((sine > 0.6).sum())
            counts[path.name] = count
            print(f"{path.name}: максимум {angles.max():g}°, синус выше 0.6 у {count} углов", file=report)

        if counts:
            best = max(counts, key=counts.get)
            print(f"Больше всего таких углов в {best} ({counts[best]})", file=report)


if __name__ == "__main__":
    main()
