import math

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class EllipticTrajectory(Trajectory):
    def __init__(self, center: Vector2D, a: float, b: float) -> None:
        if not all(math.isfinite(v) for v in (center.x, center.y, a, b)):
            raise ValueError("Все параметры должны быть конечными числами")
        if a <= 0 or b <= 0:
            raise ValueError("Полуоси должны быть положительными")
        self._center = center
        self._a = a
        self._b = b

    def __call__(self, t: float) -> Vector2D:
        return self._center + Vector2D(self._a * math.cos(t), self._b * math.sin(t))


class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> EllipticTrajectory:
        while True:
            try:
                x = float(input("Центр эллипса, x = "))
                y = float(input("Центр эллипса, y = "))
                a = float(input("Полуось a = "))
                b = float(input("Полуось b = "))
                return EllipticTrajectory(Vector2D(x, y), a, b)
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
