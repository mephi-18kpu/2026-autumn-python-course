from math import cos, isfinite, sin

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class EllipticTrajectory(Trajectory):
    def __init__(self, a: float, b: float, center: Vector2D | None = None) -> None:
        if not (a > 0 and b > 0):
            raise ValueError("Полуоси a и b должны быть положительными.")

        self._a: float = a
        self._b: float = b
        self._center: Vector2D = center if center is not None else Vector2D(0.0, 0.0)

    def __call__(self, t: float) -> Vector2D:
        return self._center + Vector2D(self._a * cos(t), self._b * sin(t))


class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> EllipticTrajectory:
        while True:
            try:
                center = Vector2D(
                    float(input("Центр, x = ")),
                    float(input("Центр, y = ")),
                )
                a = float(input("Полуось a = "))
                b = float(input("Полуось b = "))
                if not all(isfinite(v) for v in (center.x, center.y, a, b)):
                    raise ValueError("Параметры должны быть конечными числами.")
                return EllipticTrajectory(a, b, center)
            except ValueError as error:
                print(f"Введите параметры траектории заново. {error}")
