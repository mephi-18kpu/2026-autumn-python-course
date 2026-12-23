from math import pi
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from trajectories import (
    Trajectory, LinearTrajectoryFactory, EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
)


def plot_trajectory(ax, curve: Trajectory, start: float, stop: float, name: str) -> None:
    points = [curve(t) for t in np.linspace(start, stop, 401)]
    ax.plot([p.x for p in points], [p.y for p in points], label=name)


def main() -> None:
    line = LinearTrajectoryFactory().from_console()
    ellipse = EllipticTrajectoryFactory().from_console()
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    fig, ax = plt.subplots(figsize=(8, 6), layout="constrained")
    plot_trajectory(ax, line, -5, 5, "Прямая")
    plot_trajectory(ax, ellipse, 0, 2 * pi, "Эллипс")
    plot_trajectory(ax, hyperbola, -1.5, 1.5, "Гипербола")
    ax.set(xlabel="x", ylabel="y", title="Траектории на плоскости", aspect="equal")
    ax.grid(alpha=0.3)
    ax.legend()
    results = Path(__file__).resolve().parent / "results"
    results.mkdir(exist_ok=True)
    fig.savefig(results / "trajectories.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
