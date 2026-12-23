"""Самостоятельная работа по построению траекторий."""

# System imports
from collections.abc import Sequence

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


def plot_trajectory(
    ax: plt.Axes,
    trajectory: Trajectory,
    t_start: float,
    t_end: float,
    num_points: int,
    label: str,
) -> None:
    """Построить траекторию на осях Matplotlib."""
    t_values = np.linspace(t_start, t_end, num_points)
    points = [trajectory(float(t)) for t in t_values]
    xs = [point.x for point in points]
    ys = [point.y for point in points]
    ax.plot(xs, ys, label=label)


def main() -> None:
    """Создать траектории из консоли и построить их общим графиком."""
    linear = LinearTrajectoryFactory().from_console()
    ellipse = EllipticTrajectoryFactory().from_console()
    hyperbola_right = HyperbolicTrajectoryFactory().from_console()
    hyperbola_left = HyperbolicTrajectoryFactory().from_console()

    print("Контроль линейной (t=0, 3):", linear(0.0), linear(3.0))
    print("Контроль эллипса (t=0):", ellipse(0.0))
    print("Контроль гиперболы (t=0):", hyperbola_right(0.0), hyperbola_left(0.0))

    specs: Sequence[tuple[Trajectory, float, float, int, str]] = [
        (linear, 0.0, 3.0, 100, "Linear"),
        (ellipse, 0.0, 2.0 * np.pi, 300, "Elliptic"),
        (hyperbola_right, -1.5, 1.5, 200, "Hyperbolic (+1)"),
        (hyperbola_left, -1.5, 1.5, 200, "Hyperbolic (-1)"),
    ]

    fig, ax = plt.subplots(figsize=(8, 6))
    for trajectory, t_start, t_end, num_points, label in specs:
        plot_trajectory(ax, trajectory, t_start, t_end, num_points, label)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True)
    ax.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
