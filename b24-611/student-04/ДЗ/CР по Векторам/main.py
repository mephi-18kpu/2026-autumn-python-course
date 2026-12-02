
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.axes import Axes

from trajectories import (
    Trajectory,
    LinearTrajectoryFactory,
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory
)


def plot_trajectory(ax: Axes,
                    trajectory: Trajectory,
                    t_min: float,
                    t_max: float,
                    title: str,
                    color: str) -> None:

    t_s = np.linspace(t_min, t_max, 1000)

    x_s = []
    y_s = []

    for t in t_s:
        u = trajectory(float(t))

        x_s.append(u.x)
        y_s.append(u.y)

    ax.plot(x_s, y_s, color=color)

    ax.axhline(y=0, color='black', linewidth=1)
    ax.axvline(x=0, color='black', linewidth=1)

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_title(title)

    ax.set_aspect('equal')
    ax.grid()


def main():

    print("Параметры прямой:")
    line = LinearTrajectoryFactory().from_console()

    print("\nПараметры эллипса:")
    ellipse = EllipticTrajectoryFactory().from_console()

    print("\nПараметры гиперболы:")
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 12))

    plot_trajectory(ax1, line, 0, 3,
                    "Прямая", "red")

    plot_trajectory(ax2, ellipse, 0, 2 * np.pi,
                    "Эллипс", "blue")

    plot_trajectory(ax3, hyperbola, -1.5, 1.5,
                    "Гипербола", "green")

    fig.tight_layout()

    plt.show()


if __name__ == "__main__":
    main()
