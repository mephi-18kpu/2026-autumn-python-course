"""Эллиптическая траектория и её консольная фабрика."""

# System imports
from math import cos, sin, isfinite

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class EllipticTrajectory(Trajectory):
    """Эллипс с заданными полуосями и центром."""

    def __init__(
        self, a: float, b: float, center: Vector2D | None = None
    ) -> None:
        """Сохранить параметры эллипса."""
        if not (isfinite(a) and isfinite(b) and a > 0 and b > 0):
            raise ValueError("Полуоси должны быть положительными конечными числами.")

        if center is None:
            center = Vector2D(0.0, 0.0)
        if not (isfinite(center.x) and isfinite(center.y)):
            raise ValueError("Координаты центра должны быть конечными числами.")

        self._a = a
        self._b = b
        self._center = center

    def __call__(self, t: float) -> Vector2D:
        """Вернуть точку эллипса для параметра t."""
        return self._center + Vector2D(self._a * cos(t), self._b * sin(t))


class EllipticTrajectoryFactory(TrajectoryFactory):
    """Создать эллипс по параметрам из консоли."""

    def from_console(self) -> EllipticTrajectory:
        """Прочитать центр и полуоси эллипса."""
        while True:
            try:
                center = Vector2D(
                    float(input("Центр эллипса, x = ")),
                    float(input("Центр эллипса, y = ")),
                )
                a = float(input("Полуось a = "))
                b = float(input("Полуось b = "))
                return EllipticTrajectory(a, b, center)
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
