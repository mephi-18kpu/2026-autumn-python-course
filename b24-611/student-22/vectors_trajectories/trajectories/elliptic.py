"""Эллиптическая траектория и её консольная фабрика."""

# System imports
from math import cos, isfinite, sin

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory
from .console_input import read_float

#############################################


class EllipticTrajectory(Trajectory):
    """Эллипс с осями, параллельными координатным осям.

    Параметризация: x = x0 + a*cos(t), y = y0 + b*sin(t).
    """

    def __init__(self, a: float, b: float, center: Vector2D | None = None) -> None:
        """Задать полуоси и центр эллипса.

        Args:
            a: Полуось вдоль оси X, положительное конечное число.
            b: Полуось вдоль оси Y, положительное конечное число.
            center: Центр эллипса. По умолчанию начало координат.

        Raises:
            ValueError: Если полуось не является положительным конечным числом.
        """
        if not (isfinite(a) and isfinite(b) and a > 0.0 and b > 0.0):
            raise ValueError("Полуоси a и b должны быть положительными конечными числами.")

        # Vector2D изменяем (есть __setitem__), поэтому объект по умолчанию не
        # создаём в сигнатуре: он был бы общим для всех экземпляров.
        if center is None:
            center = Vector2D(0.0, 0.0)

        self._a: float = a
        self._b: float = b
        # Копия защищает траекторию от последующих изменений переданного вектора.
        self._center: Vector2D = Vector2D(center.x, center.y)

    def __call__(self, t: float) -> Vector2D:
        """Вернуть точку эллипса для параметра t."""
        offset = Vector2D(self._a * cos(t), self._b * sin(t))
        return self._center + offset


class EllipticTrajectoryFactory(TrajectoryFactory):
    """Создать эллипс по центру и полуосям из консоли."""

    def from_console(self) -> EllipticTrajectory:
        """Прочитать центр и положительные полуоси.

        Returns:
            Эллиптическая траектория.
        """
        center = Vector2D(
            read_float("Центр, x0 = "),
            read_float("Центр, y0 = "),
        )
        a = read_float("Полуось a = ", positive=True)
        b = read_float("Полуось b = ", positive=True)
        return EllipticTrajectory(a, b, center)
