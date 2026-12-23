"""Гиперболическая траектория и её консольная фабрика."""

# System imports
from math import cosh, isfinite, sinh

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class HyperbolicTrajectory(Trajectory):
    """Одна ветвь гиперболы, заданная параметрами a, b и знаком ветви."""

    def __init__(self, a: float, b: float, branch_sign: int = 1) -> None:
        """Задать параметры гиперболы.

        Args:
            a: Параметр по оси X (должен быть > 0).
            b: Параметр по оси Y (должен быть > 0).
            branch_sign: Знак ветви: 1 (правая) или -1 (левая).
        """
        if not (isfinite(a) and a > 0):
            raise ValueError("Параметр a должен быть конечным положительным числом.")
        if not (isfinite(b) and b > 0):
            raise ValueError("Параметр b должен быть конечным положительным числом.")
        if branch_sign not in (-1, 1):
            raise ValueError("Знак ветви должен быть равен 1 или -1.")

        self._a: float = float(a)
        self._b: float = float(b)
        self._branch_sign: int = branch_sign

    def __call__(self, t: float) -> Vector2D:
        """Вернуть точку гиперболы для параметра t."""
        x = self._branch_sign * self._a * cosh(t)
        y = self._b * sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    """Создать гиперболическую траекторию по параметрам из консоли."""

    def from_console(self) -> HyperbolicTrajectory:
        """Прочитать параметры a, b и знак ветви гиперболы."""
        while True:
            try:
                a = float(input("Параметр a (> 0) = "))
                b = float(input("Параметр b (> 0) = "))
                if not (isfinite(a) and a > 0 and isfinite(b) and b > 0):
                    raise ValueError("Параметры a и b должны быть конечными положительными числами.")

                branch_sign = int(input("Знак ветви (1 — правая, -1 — левая): "))
                if branch_sign not in (-1, 1):
                    raise ValueError("Знак ветви должен быть равен 1 или -1.")
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
            else:
                return HyperbolicTrajectory(a=a, b=b, branch_sign=branch_sign)
