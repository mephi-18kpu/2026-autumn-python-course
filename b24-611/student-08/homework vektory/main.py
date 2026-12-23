"""Построение линейной, эллиптической и гиперболической траекторий."""

# System imports
from math import pi

# External imports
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


def plot_trajectories(
    items: list[tuple[str, Trajectory, float, float, int]],
) -> None:
    """Построить несколько траекторий на одном графике со своими диапазонами t."""
    fig, ax = plt.subplots(figsize=(8, 6))

    for label, trajectory, t_start, t_end, points_count in items:
        t_values = np.linspace(t_start, t_end, points_count)
        xs: list[float] = []
        ys: list[float] = []

        for t in t_values:
            point = trajectory(float(t))
            xs.append(float(point.x))
            ys.append(float(point.y))

        ax.plot(xs, ys, label=label)

    ax.set_title("Траектории в плоскости XY")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.axhline(0, linewidth=0.8)
    ax.axvline(0, linewidth=0.8)
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True)
    ax.legend()

    plt.tight_layout()
    plt.show()


def main() -> None:
    """Создать три траектории из консоли и построить их одной функцией."""
    print("--- Линейная траектория ---")
    linear = LinearTrajectoryFactory().from_console()

    print("--- Эллиптическая траектория ---")
    elliptic = EllipticTrajectoryFactory().from_console()

    print("--- Гиперболическая траектория ---")
    hyperbolic = HyperbolicTrajectoryFactory().from_console()

    trajectories_to_plot: list[tuple[str, Trajectory, float, float, int]] = [
        ("Прямая", linear, 0.0, 3.0, 100),
        ("Эллипс", elliptic, 0.0, 2.0 * pi, 300),
        ("Гипербола", hyperbolic, -1.5, 1.5, 200),
    ]
    plot_trajectories(trajectories_to_plot)


if __name__ == "__main__":
    main()
