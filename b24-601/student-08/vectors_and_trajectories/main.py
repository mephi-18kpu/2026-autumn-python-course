from math import pi

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes

from trajectories import (
    Trajectory,
    LinearTrajectoryFactory,
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
)


def plot_trajectory(ax: Axes, trajectory: Trajectory,
                    t_min: float, t_max: float,
                    label: str, points: int = 400) -> None:
    t_values = np.linspace(t_min, t_max, points)
    positions = [trajectory(float(t)) for t in t_values]
    ax.plot([p.x for p in positions],
            [p.y for p in positions], label=label)


def main() -> None:
    print("Линейная траектория")
    linear = LinearTrajectoryFactory().from_console()

    print("\nЭллиптическая траектория")
    elliptic = EllipticTrajectoryFactory().from_console()

    print("\nГиперболическая траектория")
    hyperbolic = HyperbolicTrajectoryFactory().from_console()

    fig, ax = plt.subplots(figsize=(9, 7))

    plot_trajectory(ax, linear, 0, 3, "Прямая")
    plot_trajectory(ax, elliptic, 0, 2 * pi, "Эллипс")
    plot_trajectory(ax, hyperbolic, -2, 2, "Гипербола")

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Траектории на плоскости")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
