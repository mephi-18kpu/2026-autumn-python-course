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

#############################################


def plot_trajectories(
    curves: list[tuple[Trajectory, str, tuple[float, float]]],
    num_points: int = 200,
) -> None:
    fig, ax = plt.subplots(figsize=(8, 6))

    for trajectory, label, (t_min, t_max) in curves:
        t_values = np.linspace(t_min, t_max, num_points)
        points = [trajectory(float(t)) for t in t_values]
        x_coords = [point.x for point in points]
        y_coords = [point.y for point in points]
        ax.plot(x_coords, y_coords, label=label)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Траектории на плоскости")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.grid(True)
    ax.legend()
    ax.axis("equal")
    plt.show()


def main() -> None:
    """Запросить параметры трёх кривых и построить их."""
    print("--- Прямая ---")
    linear = LinearTrajectoryFactory().from_console()

    print("\n--- Эллипс ---")
    elliptic = EllipticTrajectoryFactory().from_console()

    print("\n--- Гипербола ---")
    hyperbolic = HyperbolicTrajectoryFactory().from_console()

    curves: list[tuple[Trajectory, str, tuple[float, float]]] = [
        (linear, "Прямая", (0.0, 3.0)),
        (elliptic, "Эллипс", (0.0, 2 * pi)),
        (hyperbolic, "Гипербола", (-1.5, 1.5)),
    ]

    plot_trajectories(curves)


if __name__ == "__main__":
    main()
