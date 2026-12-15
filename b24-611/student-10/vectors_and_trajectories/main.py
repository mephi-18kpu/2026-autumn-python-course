
"""Построение прямой, эллипса и гиперболы по параметрам из консоли."""

# System imports
from math import pi

# External imports
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
import numpy as np

# User imports
from trajectories import (
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
    LinearTrajectoryFactory,
    Trajectory,
)

#############################################


def plot_trajectory(
    ax: Axes,
    trajectory: Trajectory,
    t_start: float,
    t_end: float,
    points_count: int,
    label: str,
) -> None:
    """Вычислить точки траектории на отрезке [t_start, t_end] и построить график."""
    t_values = np.linspace(t_start, t_end, points_count)
    x_coords = []
    y_coords = []

    for t in t_values:
        point = trajectory(float(t))
        x_coords.append(point.x)
        y_coords.append(point.y)

    ax.plot(x_coords, y_coords, label=label)


def main() -> None:
    """Создать три траектории из консоли и отобразить их на одном графике."""
    print("--- Прямая ---")
    linear = LinearTrajectoryFactory().from_console()

    print("--- Эллипс ---")
    elliptic = EllipticTrajectoryFactory().from_console()

    print("--- Гипербола ---")
    hyperbolic = HyperbolicTrajectoryFactory().from_console()

    fig, ax = plt.subplots(figsize=(8, 6))

    plot_trajectory(ax, linear, 0.0, 3.0, 100, "Прямая")
    plot_trajectory(ax, elliptic, 0.0, 2 * pi, 200, "Эллипс")
    plot_trajectory(ax, hyperbolic, -1.5, 1.5, 200, "Гипербола")

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Параметрические траектории")
    ax.grid(True)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()
