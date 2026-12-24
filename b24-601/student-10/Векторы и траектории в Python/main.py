# System imports
import math
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports
from trajectories import (
    Trajectory, LinearTrajectoryFactory, EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
)


def plot_trajectory(ax, trajectory: Trajectory, start: float, end: float, label: str) -> None:
    x = []
    y = []
    for t in np.linspace(start, end, 401):
        point = trajectory(float(t))
        x.append(point.x)
        y.append(point.y)
    ax.plot(x, y, label=label)


def main() -> None:
    print("Пары чисел вводите через пробел, дробную часть отделяйте точкой.")
    try:
        line = LinearTrajectoryFactory().from_console()
        ellipse = EllipticTrajectoryFactory().from_console()
        hyperbola = HyperbolicTrajectoryFactory().from_console()
    except ValueError as error:
        print("Проверьте параметры:", error)
        return

    fig, ax = plt.subplots(figsize=(8, 7))
    plot_trajectory(ax, line, 0, 3, "Прямая")
    plot_trajectory(ax, ellipse, 0, 2 * math.pi, "Эллипс")
    plot_trajectory(ax, hyperbola, -1.5, 1.5, "Гипербола")
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Траектории движения")
    ax.grid()
    ax.legend()
    fig.tight_layout()
    path = Path(__file__).with_name("trajectories.png")
    fig.savefig(path)
    print("График сохранён:", path)
    if plt.get_backend().lower() != "agg":
        plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
