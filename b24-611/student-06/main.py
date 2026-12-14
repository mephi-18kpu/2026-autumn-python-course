"""Построение прямой, эллипса и гиперболы по параметрам из консоли."""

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

def plot_trajectories(
    curves: list[tuple[str, Trajectory, tuple[float, float]]],
    points: int = 500,
) -> None:

    fig, ax = plt.subplots()

    for label, trajectory, (t_min, t_max) in curves:
        positions = [trajectory(t) for t in np.linspace(t_min, t_max, points)]
        xs = [position.x for position in positions]
        ys = [position.y for position in positions]
        ax.plot(xs, ys, label=label)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Траектории")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True)
    ax.legend()
    plt.show()

def main() -> None:
    """Создать три кривые через консоль и построить их."""
    print("Прямая")
    line = LinearTrajectoryFactory().from_console()

    print("Эллипс")
    ellipse = EllipticTrajectoryFactory().from_console()

    print("Гипербола")
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    plot_trajectories([
        ("Прямая", line, (-5.0, 5.0)),
        ("Эллипс", ellipse, (0.0, 2 * pi)),
        ("Гипербола", hyperbola, (-1.5, 1.5)),
    ])

if __name__ == "__main__":
    main()
