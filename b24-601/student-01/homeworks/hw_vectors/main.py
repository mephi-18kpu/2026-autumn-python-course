from math import pi

import matplotlib.pyplot as plt
import numpy as np

from trajectories import (
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
    LinearTrajectoryFactory,
    Trajectory,
)


def plot_trajectories(curves: list[tuple[str, Trajectory, float, float]], points_count: int = 400) -> None:
    fig, ax = plt.subplots(figsize=(8, 8))

    for name, trajectory, t_min, t_max in curves:
        points = [trajectory(float(t)) for t in np.linspace(t_min, t_max, points_count)]
        ax.plot([p.x for p in points], [p.y for p in points], label=name)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Траектории")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True)
    ax.legend()
    plt.show()


def main() -> None:
    print("Прямая")
    line = LinearTrajectoryFactory().from_console()
    print("Эллипс")
    ellipse = EllipticTrajectoryFactory().from_console()
    print("Гипербола")
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    plot_trajectories([
        ("Прямая", line, 0.0, 3.0),
        ("Эллипс", ellipse, 0.0, 2 * pi),
        ("Гипербола", hyperbola, -1.5, 1.5),
    ])


if __name__ == "__main__":
    main()
