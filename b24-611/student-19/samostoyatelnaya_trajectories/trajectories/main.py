import math

import matplotlib.pyplot as plt
import numpy as np

from trajectories import (EllipticTrajectoryFactory, HyperbolicTrajectoryFactory,
                          LinearTrajectoryFactory, Trajectory)


def plot_trajectory(ax, trajectory: Trajectory, t_values, label: str):
    points = [trajectory(float(t)) for t in t_values]
    x_values = [point.x for point in points]
    y_values = [point.y for point in points]
    ax.plot(x_values, y_values, label=label)


def main():
    print("Прямая")
    line = LinearTrajectoryFactory().from_console()

    print("Эллипс")
    ellipse = EllipticTrajectoryFactory().from_console()

    print("Гипербола")
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    print("Прямая при t = 3:", line(3))
    print("Эллипс при t = 0:", ellipse(0))
    print("Гипербола при t = 0:", hyperbola(0))

    _, ax = plt.subplots()
    plot_trajectory(ax, line, np.linspace(0, 3, 100), "Прямая")
    plot_trajectory(ax, ellipse, np.linspace(0, 2 * math.pi, 200), "Эллипс")
    plot_trajectory(ax, hyperbola, np.linspace(-1.5, 1.5, 101), "Гипербола")

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()
