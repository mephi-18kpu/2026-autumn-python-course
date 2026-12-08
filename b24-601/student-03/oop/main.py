from math import pi

import matplotlib.pyplot as plt

from trajectories import *
from vector2d import Vector2D



def build_curve(
    trajectory,
    t_start: float,
    t_end: float,
    points_count: int,
    label: str,
) -> None:
    if points_count < 2:
        raise ValueError("Число точек должно быть не меньше 2.")

    step = (t_end - t_start) / (points_count - 1)
    xs: list[float] = []
    ys: list[float] = []

    for i in range(points_count):
        t = t_start + i * step
        point: Vector2D = trajectory(t)
        xs.append(point.x)
        ys.append(point.y)

    plt.plot(xs, ys, label=label)


def main() -> None:
    print("=== Прямая ===")
    linear = LinearTrajectoryFactory().from_console()

    print("\n=== Эллипс ===")
    elliptic = EllipticTrajectoryFactory().from_console()

    print("\n=== Гипербола ===")
    hyperbolic = HyperbolicTrajectoryFactory().from_console()

    plt.figure(figsize=(8, 8))

    build_curve(linear, t_start=-5.0, t_end=5.0, points_count=200, label="Прямая")
    build_curve(elliptic, t_start=0.0, t_end=2 * pi, points_count=300, label="Эллипс")
    build_curve(hyperbolic, t_start=-1.5, t_end=1.5, points_count=300, label="Гипербола")

    plt.axhline(0, color="black", linewidth=0.5)
    plt.axvline(0, color="black", linewidth=0.5)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.axis("equal")
    plt.legend()
    plt.title("Траектории: прямая, эллипс, гипербола")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()


if __name__ == "__main__":
    main()
