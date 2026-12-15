
"""Эллиптическая траектория и её консольная фабрика."""

# System imports
from math import cos, isfinite, sin

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class EllipticTrajectory(Trajectory):
    """Эллипс, заданный полуосями и центром."""

    def __init__(
        self,
        a: float,
        b: float,
        center: Vector2D | None = None,
    ) -> None:
        if not (isfinite(a) and a > 0 and isfinite(b) and b > 0):
            raise ValueError("Полуоси эллипса должны быть положительными числами.")

        self._a: float = a
        self._b: float = b
        if center is None:
            self._center: Vector2D = Vector2D(0.0, 0.0)
        else:
            self._center = center

    def __call__(self, t: float) -> Vector2D:
        offset = Vector2D(self._a * cos(t), self._b * sin(t))
        return self._center + offset


class EllipticTrajectoryFactory(TrajectoryFactory):
    """Создать эллипс по центру и полуосям из консоли."""

    def from_console(self) -> EllipticTrajectory:
        while True:
            try:
                center = Vector2D(
                    float(input("Центр эллипса, x0 = ")),
                    float(input("Центр эллипса, y0 = ")),
                )
                if not (isfinite(center.x) and isfinite(center.y)):
                    raise ValueError("Координаты центра должны быть конечными числами.")

                a = float(input("Полуось a = "))
                b = float(input("Полуось b = "))
                return EllipticTrajectory(a, b, center=center)
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
