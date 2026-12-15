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

    def __init__(self, a: float, b: float, branch: int = 1) -> None:
        if not (isfinite(a) and a > 0 and isfinite(b) and b > 0):
            raise ValueError("Параметры a и b должны быть положительными числами.")
        if branch not in (-1, 1):
            raise ValueError("Знак ветви должен быть равен 1 или -1.")

        self._a: float = a
        self._b: float = b
        self._branch: int = branch

    def __call__(self, t: float) -> Vector2D:
        return Vector2D(self._branch * self._a * cosh(t), self._b * sinh(t))


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    """Создать ветвь гиперболы по параметрам из консоли."""

    def from_console(self) -> HyperbolicTrajectory:
        while True:
            try:
                a = float(input("Параметр гиперболы a = "))
                b = float(input("Параметр гиперболы b = "))
                branch = int(input("Знак ветви (1 или -1) = "))
                return HyperbolicTrajectory(a, b, branch=branch)
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")

