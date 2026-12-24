"""Гиперболическая траектория и её консольная фабрика."""

# System imports
from math import cosh, sinh, isfinite

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class HyperbolicTrajectory(Trajectory):
    """Гипербола с заданными параметрами и знаком ветви."""

    def __init__(self, a: float, b: float, branch: int) -> None:
        """Сохранить параметры гиперболы."""
        if not (isfinite(a) and isfinite(b) and a > 0 and b > 0):
            raise ValueError("Параметры a и b должны быть положительными конечными числами.")
        if branch not in (-1, 1):
            raise ValueError("Знак ветви должен быть 1 или -1.")

        self._a = a
        self._b = b
        self._branch = branch

    def __call__(self, t: float) -> Vector2D:
        """Вернуть точку выбранной ветви для параметра t."""
        return Vector2D(
            self._branch * self._a * cosh(t),
            self._b * sinh(t),
        )


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    """Создать гиперболу по параметрам из консоли."""

    def from_console(self) -> HyperbolicTrajectory:
        """Прочитать a, b и знак ветви гиперболы."""
        while True:
            try:
                a = float(input("Параметр гиперболы a = "))
                b = float(input("Параметр гиперболы b = "))
                branch = int(input("Знак ветви (1 или -1) = "))
                return HyperbolicTrajectory(a, b, branch)
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
