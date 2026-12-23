from collections.abc import Callable
from dataclasses import dataclass
from math import pi

import matplotlib.pyplot as plt

from trajectories import (
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
    LinearTrajectoryFactory,
)
from vector2d import Vector2D


@dataclass(frozen=True)
class CurveConfig:
    label: str
    factory_cls: type
    t_start: float
    t_end: float
    points_count: int


def sample_points(
    trajectory: Callable[[float], Vector2D],
    t_start: float,
    t_end: float,
    points_count: int,
) -> tuple[list[float], list[float]]:
    if points_count < 2:
        raise ValueError("Число точек должно быть не меньше 2.")
    if t_end <= t_start:
        raise ValueError("Конец интервала t_end должен быть больше t_start.")

    step = (t_end - t_start) / (points_count - 1)
    points = [trajectory(t_start + i * step) for i in range(points_count)]
    return [p.x for p in points], [p.y for p in points]


def build_curve(
    ax: plt.Axes,
    trajectory: Callable[[float], Vector2D],
    t_start: float,
    t_end: float,
    points_count: int,
    label: str,
) -> None:
    xs, ys = sample_points(trajectory, t_start, t_end, points_count)
    ax.plot(xs, ys, label=label)


def main() -> None:
    configs = (
        CurveConfig("Прямая", LinearTrajectoryFactory, -5.0, 5.0, 200),
        CurveConfig("Эллипс", EllipticTrajectoryFactory, 0.0, 2 * pi, 300),
        CurveConfig("Гипербола", HyperbolicTrajectoryFactory, -1.5, 1.5, 300),
    )

    loaded_curves = []
    for cfg in configs:
        print(f"\n=== {cfg.label} ===")
        trajectory = cfg.factory_cls().from_console()
        loaded_curves.append((cfg, trajectory))

    _, ax = plt.subplots(figsize=(8, 8))
    for cfg, trajectory in loaded_curves:
        build_curve(
            ax,
            trajectory,
            t_start=cfg.t_start,
            t_end=cfg.t_end,
            points_count=cfg.points_count,
            label=cfg.label,
        )

    ax.axhline(0, color="black", linewidth=0.5)
    ax.axvline(0, color="black", linewidth=0.5)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.axis("equal")
    ax.legend()
    ax.set_title("Траектории: прямая, эллипс, гипербола")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    plt.show()


if __name__ == "__main__":
    main()
