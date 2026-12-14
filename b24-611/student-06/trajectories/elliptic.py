"""Эллиптическая траектория и её консольная фабрика."""

# System imports
from math import cos, isfinite, sin

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################

class EllipticTrajectory(Trajectory):
    """Эллипс с осями вдоль координатных осей, заданный центром и полуосями."""

    def __init__(self, center: Vector2D, a: float, b: float) -> None:
        """Задать параметры эллипса.

        Args:
            center: Центр эллипса.
            a: Полуось вдоль оси x, a > 0.
            b: Полуось вдоль оси y, b > 0.
        """
        self._center: Vector2D = center
        self._a: float = a
        self._b: float = b

    def __call__(self, t: float) -> Vector2D:
        """Вернуть положение на эллипсе для параметра t.

        При t от 0 до 2π эллипс обходится полностью.
        """
        return self._center + Vector2D(self._a * cos(t), self._b * sin(t))

class EllipticTrajectoryFactory(TrajectoryFactory):
    """Создать эллипс по центру и полуосям."""

    def from_console(self) -> EllipticTrajectory:
        """Прочитать центр и положительные полуоси a и b.

        Returns:
            Эллиптическая траектория.
        """
        while True:
            try:
                center = Vector2D(
                    float(input("Центр, x = ")),
                    float(input("Центр, y = ")),
                )
                if not (isfinite(center.x) and isfinite(center.y)):
                    raise ValueError("Координаты центра должны быть конечными числами.")

                a = float(input("Полуось a = "))
                b = float(input("Полуось b = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Полуоси должны быть конечными числами.")
                if a <= 0 or b <= 0:
                    raise ValueError("Полуоси должны быть положительными.")
            except ValueError as error:
                print(f"Введите параметры траектории заново. {error}")
            else:
                return EllipticTrajectory(center, a, b)
