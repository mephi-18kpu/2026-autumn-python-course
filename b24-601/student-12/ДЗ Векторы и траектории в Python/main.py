import math

import matplotlib.pyplot as plt
import numpy as np

from trajectories import (
    Trajectory,
    LinearTrajectoryFactory,
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
)


def plot_trajectory(ax, trajectory: Trajectory, start, end, name):
    x = []
    y = []
    # Для каждого t нахожу точку и отдельно записываю её x и y.
    for t in np.linspace(start, end, 201):
        point = trajectory(float(t))
        x.append(point.x)
        y.append(point.y)
    ax.plot(x, y, label=name)


def main():
    line = LinearTrajectoryFactory().from_console()
    ellipse = EllipticTrajectoryFactory().from_console()
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    fig, ax = plt.subplots()
    plot_trajectory(ax, line, 0, 3, "Прямая")
    # От 0 до 2π получается один полный оборот.
    plot_trajectory(ax, ellipse, 0, 2 * math.pi, "Эллипс")
    plot_trajectory(ax, hyperbola, -1.5, 1.5, "Гипербола")

    # Одинаковый масштаб по осям сохраняет форму кривых.
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid()
    ax.legend()
    plt.show()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print("Ошибка ввода:", error)
