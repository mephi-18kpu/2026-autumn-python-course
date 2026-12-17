"""Построение прямой, эллипса и гиперболы одной функцией."""

# System imports
from math import pi

# External imports
from matplotlib.axes import Axes
import matplotlib.pyplot as plt
import numpy as np

# User imports
from trajectories import (
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
    LinearTrajectoryFactory,
    Trajectory,
)

#############################################

POINTS_COUNT = 200


def sample_trajectory(
    trajectory: Trajectory,
    t_min: float,
    t_max: float,
    points_count: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Вычислить координаты точек траектории для равномерной сетки t.

    Args:
        trajectory: Траектория, вызываемая как trajectory(t).
        t_min: Начало диапазона параметра.
        t_max: Конец диапазона параметра.
        points_count: Число точек сетки.

    Returns:
        Массивы координат x и y длиной points_count.
    """
    t_values = np.linspace(t_min, t_max, points_count)
    x_values = np.empty(points_count)
    y_values = np.empty(points_count)

    for index, t in enumerate(t_values):
        # float(t) превращает np.float64 в обычное число Python.
        point = trajectory(float(t))
        x_values[index] = point.x
        y_values[index] = point.y

    return x_values, y_values


def plot_trajectory(
    ax: Axes,
    trajectory: Trajectory,
    t_min: float,
    t_max: float,
    label: str,
) -> None:
    """Построить траекторию на осях ax для заданного диапазона t."""
    x_values, y_values = sample_trajectory(trajectory, t_min, t_max, POINTS_COUNT)
    ax.plot(x_values, y_values, label=f"{label}, t от {t_min:g} до {t_max:g}")


def main() -> None:
    """Создать три кривые из консоли и построить их на одном графике."""
    print("Прямая")
    linear = LinearTrajectoryFactory().from_console()
    print("Эллипс")
    ellipse = EllipticTrajectoryFactory().from_console()
    print("Гипербола")
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    # Для каждой кривой свой диапазон параметра t.
    curves = [
        (linear, 0.0, 3.0, "Прямая"),
        (ellipse, 0.0, 2.0 * pi, "Эллипс"),
        (hyperbola, -1.5, 1.5, "Гипербола"),
    ]

    figure, ax = plt.subplots(figsize=(8, 8))
    for trajectory, t_min, t_max, label in curves:
        plot_trajectory(ax, trajectory, t_min, t_max, label)

    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Траектории")
    ax.grid(True)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()
