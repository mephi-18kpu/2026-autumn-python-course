from math import pi

import matplotlib.pyplot as plt
import numpy as np

from trajectories import EllipticTrajectoryFactory, HyperbolicTrajectoryFactory, LinearTrajectoryFactory


def draw(ax, curve, left, right, title):
    times = np.linspace(left, right, 301)
    points = [curve(float(t)) for t in times]
    x = [point.x for point in points]
    y = [point.y for point in points]
    ax.plot(x, y, label=title)


def main():
    try:
        line = LinearTrajectoryFactory().from_console()
        ellipse = EllipticTrajectoryFactory().from_console()
        branch = HyperbolicTrajectoryFactory().from_console()
    except ValueError as error:
        print("Ошибка ввода:", error)
        return

    fig, ax = plt.subplots(figsize=(8, 6))
    draw(ax, line, 0, 3, "Прямая")
    draw(ax, ellipse, 0, 2 * pi, "Эллипс")
    draw(ax, branch, -1.5, 1.5, "Гипербола")
    ax.set(title="Траектории на плоскости", xlabel="x", ylabel="y", aspect="equal")
    ax.legend()
    ax.grid(alpha=0.5)
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
