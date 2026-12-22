"""Гипербола и её консольная фабрика."""

# System imports
from math import cosh, sinh, isfinite

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class HyperbolicTrajectory(Trajectory):
    """Ветвь гиперболы с полуосями a, b и знаком ветви branch."""

    def __init__(self, a: float, b: float, branch: int = 1) -> None:
        """Задать параметры гиперболы.

        Args:
            a: Полуось по оси X.
            b: Полуось по оси Y.
            branch: Знак ветви: 1 — правая, -1 — левая.
        """
        if branch not in (-1, 1):
            raise ValueError("Знак ветви должен быть 1 или -1.")

        self._a: float = a
        self._b: float = b
        self._branch: int = branch

    @property
    def a(self) -> float:
        """Вернуть полуось a."""
        return self._a

    @property
    def b(self) -> float:
        """Вернуть полуось b."""
        return self._b

    @property
    def branch(self) -> int:
        """Вернуть знак ветви."""
        return self._branch

    def __call__(self, t: float) -> Vector2D:
        """Вернуть положение на выбранной ветви гиперболы."""
        return Vector2D(
            self._branch * self._a * cosh(t),
            self._b * sinh(t),
        )


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    """Создать гиперболу по полуосям и знаку ветви."""

    def from_console(self) -> HyperbolicTrajectory:
        """Прочитать полуоси и знак ветви.

        Returns:
            Траектория-гипербола.
        """
        while True:
            try:
                a = float(input("Полуось a (> 0) = "))
                b = float(input("Полуось b (> 0) = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Полуоси должны быть конечными числами.")
                if a <= 0 or b <= 0:
                    raise ValueError("Полуоси должны быть положительными.")

                branch = int(input("Знак ветви (1 — правая, -1 — левая) = "))
                if branch not in (-1, 1):
                    raise ValueError("Знак ветви должен быть 1 или -1.")
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
            else:
                return HyperbolicTrajectory(a, b, branch)