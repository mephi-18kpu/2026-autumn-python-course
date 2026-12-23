"""Гиперболическая траектория и её консольная фабрика."""

# System imports
from math import cosh, isfinite, sinh

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class HyperbolicTrajectory(Trajectory):
    """Ветвь гиперболы, заданная параметрами a, b и знаком ветви."""

    def __init__(self, a: float, b: float, branch_sign: int = 1) -> None:
        if not (isfinite(a) and isfinite(b)) or a <= 0 or b <= 0:
            raise ValueError("Параметры a и b должны быть конечными положительными числами.")
        if branch_sign not in (-1, 1):
            raise ValueError("Знак ветви должен быть равен 1 или -1.")

        self._a: float = float(a)
        self._b: float = float(b)
        self._branch_sign: int = branch_sign

    def __call__(self, t: float) -> Vector2D:
        """Вернуть положение на ветви гиперболы для параметра t."""
        x = self._branch_sign * self._a * cosh(t)
        y = self._b * sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    """Создать ветвь гиперболы по параметрам из консоли."""

    def from_console(self) -> HyperbolicTrajectory:
        while True:
            try:
                a = float(input("Параметр a (> 0) = "))
                b = float(input("Параметр b (> 0) = "))
                if not (isfinite(a) and isfinite(b)) or a <= 0 or b <= 0:
                    raise ValueError("Параметры a и b должны быть конечными положительными числами.")

                raw_sign = int(input("Знак ветви (1 или -1) = "))
                if raw_sign not in (-1, 1):
                    raise ValueError("Знак ветви должен быть равен 1 или -1.")
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
            else:
                return HyperbolicTrajectory(a=a, b=b, branch_sign=raw_sign)
