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
        if not (isfinite(a) and isfinite(b)) or a <= 0 or b <= 0:
            raise ValueError("Полуоси a и b должны быть конечными положительными числами.")
        resolved_center = Vector2D(0.0, 0.0) if center is None else center
        if not (isfinite(resolved_center.x) and isfinite(resolved_center.y)):
            raise ValueError("Координаты центра должны быть конечными числами.")

        self._a: float = float(a)
        self._b: float = float(b)
        self._center: Vector2D = resolved_center

    def __call__(self, t: float) -> Vector2D:
        """Вернуть положение на эллипсе для параметра t."""
        offset = Vector2D(self._a * cos(t), self._b * sin(t))
        return self._center + offset


class EllipticTrajectoryFactory(TrajectoryFactory):
    """Создать эллипс по центру и полуосям."""

    def from_console(self) -> EllipticTrajectory:
        while True:
            try:
                center = Vector2D(
                    float(input("Центр эллипса, x0 = ")),
                    float(input("Центр эллипса, y0 = ")),
                )
                if not (isfinite(center.x) and isfinite(center.y)):
                    raise ValueError("Координаты центра должны быть конечными числами.")

                a = float(input("Полуось a (> 0) = "))
                b = float(input("Полуось b (> 0) = "))
                if not (isfinite(a) and isfinite(b)) or a <= 0 or b <= 0:
                    raise ValueError("Полуоси a и b должны быть конечными положительными числами.")
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
            else:
                return EllipticTrajectory(a=a, b=b, center=center)
