import math

import matplotlib.pyplot as plt

from trajectories import (
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
    ParabolicTrajectoryFactory,
)


def plot_trajectory(trajectory, t_min, t_max, label, n=400):
    ts = [t_min + (t_max - t_min) * i / (n - 1) for i in range(n)]
    xs, ys = zip(*(trajectory.point(t) for t in ts))
    plt.plot(xs, ys, label=label)


def main():
    parabola = ParabolicTrajectoryFactory().from_console()
    ellipse = EllipticTrajectoryFactory().from_console()
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    plot_trajectory(parabola, -3, 3, "Парабола")
    plot_trajectory(ellipse, 0, 2 * math.pi, "Эллипс")
    plot_trajectory(hyperbola, -1.5, 1.5, "Гипербола")

    plt.xlabel("x")
    plt.ylabel("y")
    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
