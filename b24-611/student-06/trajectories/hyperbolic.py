"""Гиперболическая траектория и её консольная фабрика."""

# System imports
from math import cosh, isfinite, sinh

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################

class HyperbolicTrajectory(Trajectory):
    """Ветвь гиперболы x²/a² - y²/b² = 1 с центром в начале координат."""

    def __init__(self, a: float, b: float, branch: int) -> None:
        """Задать параметры гиперболы.

        Args:
            a: Параметр вдоль оси x, a > 0.
            b: Параметр вдоль оси y, b > 0.
            branch: Знак ветви: 1 — правая, -1 — левая.
        """
        self._a: float = a
        self._b: float = b
        self._branch: int = branch

    def __call__(self, t: float) -> Vector2D:
        """Вернуть положение на ветви гиперболы для параметра t."""
        return Vector2D(
            self._branch * self._a * cosh(t),
            self._b * sinh(t),
        )

class HyperbolicTrajectoryFactory(TrajectoryFactory):
    """Создать ветвь гиперболы по параметрам a, b и знаку ветви."""

    def from_console(self) -> HyperbolicTrajectory:
        """Прочитать положительные a и b и знак ветви (1 или -1).

        Returns:
            Гиперболическая траектория.
        """
        while True:
            try:
                a = float(input("Параметр a = "))
                b = float(input("Параметр b = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Параметры a и b должны быть конечными числами.")
                if a <= 0 or b <= 0:
                    raise ValueError("Параметры a и b должны быть положительными.")

                branch = int(input("Ветвь (1 — правая, -1 — левая) = "))
                if branch not in (1, -1):
                    raise ValueError("Знак ветви должен быть 1 или -1.")
            except ValueError as error:
                print(f"Введите параметры траектории заново. {error}")
            else:
                return HyperbolicTrajectory(a, b, branch)
