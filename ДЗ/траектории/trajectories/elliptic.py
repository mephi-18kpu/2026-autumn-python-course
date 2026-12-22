"""Эллипс и его консольная фабрика."""

# System imports
from math import cos, sin, isfinite

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class EllipticTrajectory(Trajectory):
    """Эллипс с центром в точке center и полуосями a, b."""

    def __init__(self, center: Vector2D, a: float, b: float) -> None:
        """Задать параметры эллипса.

        Args:
            center: Центр эллипса.
            a: Полуось по оси X.
            b: Полуось по оси Y.
        """
        self._center: Vector2D = center
        self._a: float = a
        self._b: float = b

    def __call__(self, t: float) -> Vector2D:
        """Вернуть положение на эллипсе для параметра t."""
        return Vector2D(
            self._center.x + self._a * cos(t),
            self._center.y + self._b * sin(t),
        )


class EllipticTrajectoryFactory(TrajectoryFactory):
    """Создать эллипс по центру и полуосям."""

    def from_console(self) -> EllipticTrajectory:
        """Прочитать центр и полуоси эллипса.

        Returns:
            Траектория-эллипс.
        """
        while True:
            try:
                cx = float(input("Центр эллипса, x = "))
                cy = float(input("Центр эллипса, y = "))
                if not (isfinite(cx) and isfinite(cy)):
                    raise ValueError("Координаты центра должны быть конечными числами.")
                center = Vector2D(cx, cy)

                a = float(input("Полуось a (> 0) = "))
                b = float(input("Полуось b (> 0) = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Полуоси должны быть конечными числами.")
                if a <= 0 or b <= 0:
                    raise ValueError("Полуоси должны быть положительными.")
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
            else:
                return EllipticTrajectory(center, a, b)