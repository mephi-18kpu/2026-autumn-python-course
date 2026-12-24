"""Создание и построение трёх траекторий по параметрам из консоли."""

# System imports
from math import pi
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
import numpy as np

# User imports
from trajectories import (
    Trajectory,
    LinearTrajectoryFactory,
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
)

#############################################


def plot_trajectory(
    ax: Axes,
    trajectory: Trajectory,
    t_start: float,
    t_end: float,
    label: str,
    count: int = 300,
) -> None:
    """Вычислить точки траектории и построить её на переданных осях."""
    t_values = np.linspace(t_start, t_end, count)
    points = [trajectory(float(t)) for t in t_values]

    x_values = [point.x for point in points]
    y_values = [point.y for point in points]

    ax.plot(x_values, y_values, label=label)


def main() -> None:
    print("Линейная траектория")
    linear = LinearTrajectoryFactory().from_console()

    print("\nЭллиптическая траектория")
    ellipse = EllipticTrajectoryFactory().from_console()

    print("\nГиперболическая траектория")
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    fig, ax = plt.subplots(figsize=(9, 8))

    plot_trajectory(ax, linear, 0, 3, "Прямая")
    plot_trajectory(ax, ellipse, 0, 2 * pi, "Эллипс")
    plot_trajectory(ax, hyperbola, -1.5, 1.5, "Гипербола")

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Линейная, эллиптическая и гиперболическая траектории")
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, alpha=0.4)
    ax.legend()

    fig.tight_layout()
    fig.savefig(Path(__file__).with_name("trajectories.png"), dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
