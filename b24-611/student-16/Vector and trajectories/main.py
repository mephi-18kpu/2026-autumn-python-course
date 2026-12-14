
from math import pi
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
import numpy as np

from trajectories import (
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
    LinearTrajectoryFactory,
    Trajectory,
)


def plot_trajectory(
    ax: Axes,
    trajectory: Trajectory,
    t_start: float,
    t_stop: float,
    num_points: int,
    label: str,
) -> None:
    
    t_values = np.linspace(t_start, t_stop, num_points)
    points = [trajectory(float(t)) for t in t_values]

    x_coords = [point.x for point in points]
    y_coords = [point.y for point in points]

    ax.plot(x_coords, y_coords, label=label)


def main() -> None:

    print("=== Настройка прямой ===")
    linear_traj = LinearTrajectoryFactory().from_console()

    print("\n=== Настройка эллипса ===")
    elliptic_traj = EllipticTrajectoryFactory().from_console()

    print("\n=== Настройка гиперболы ===")
    hyperbolic_traj = HyperbolicTrajectoryFactory().from_console()

    print("\nКонтрольные точки:")
    print(f"Прямая (t=0): {linear_traj(0.0)}, (t=3): {linear_traj(3.0)}")
    print(f"Эллипс (t=0): {elliptic_traj(0.0)}")
    print(f"Гипербола (t=0): {hyperbolic_traj(0.0)}")

    fig, ax = plt.subplots(figsize=(8, 6))

    plot_trajectory(ax, linear_traj, t_start=0.0, t_stop=3.0, num_points=100, label="Прямая")
    plot_trajectory(ax, elliptic_traj, t_start=0.0, t_stop=2 * pi, num_points=200, label="Эллипс")
    plot_trajectory(ax, hyperbolic_traj, t_start=-1.5, t_stop=1.5, num_points=200, label="Гипербола")

    ax.set_title("Параметрические траектории на плоскости")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.grid(True)
    ax.axis("equal")
    ax.legend()

    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
