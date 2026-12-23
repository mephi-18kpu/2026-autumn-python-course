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
        """Задать параметры эллипса.

        Args:
            a: Полуось вдоль оси X (должна быть > 0).
            b: Полуось вдоль оси Y (должна быть > 0).
            center: Центр эллипса. По умолчанию (0, 0).
        """
        if not (isfinite(a) and a > 0):
            raise ValueError("Полуось a должна быть конечным положительным числом.")
        if not (isfinite(b) and b > 0):
            raise ValueError("Полуось b должна быть конечным положительным числом.")

        self._a: float = float(a)
        self._b: float = float(b)
        self._center: Vector2D = Vector2D(0.0, 0.0) if center is None else center

    def __call__(self, t: float) -> Vector2D:
        """Вернуть точку эллипса для параметра t."""
        x = self._center.x + self._a * cos(t)
        y = self._center.y + self._b * sin(t)
        return Vector2D(x, y)


class EllipticTrajectoryFactory(TrajectoryFactory):
    """Создать эллиптическую траекторию по параметрам из консоли."""

    def from_console(self) -> EllipticTrajectory:
        """Прочитать центр и полуоси эллипса."""
        while True:
            try:
                center_x = float(input("Центр эллипса, x0 = "))
                center_y = float(input("Центр эллипса, y0 = "))
                if not (isfinite(center_x) and isfinite(center_y)):
                    raise ValueError("Координаты центра должны быть конечными числами.")

                a = float(input("Полуось a (> 0) = "))
                b = float(input("Полуось b (> 0) = "))
                if not (isfinite(a) and a > 0 and isfinite(b) and b > 0):
                    raise ValueError("Полуоси a и b должны быть конечными положительными числами.")
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
            else:
                return EllipticTrajectory(a=a, b=b, center=Vector2D(center_x, center_y))
