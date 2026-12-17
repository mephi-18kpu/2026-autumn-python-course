"""Гиперболическая траектория и её консольная фабрика."""

# System imports
from math import cosh, isfinite, sinh

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory
from .console_input import read_float

#############################################


class HyperbolicTrajectory(Trajectory):
    """Одна ветвь гиперболы (x/a)^2 - (y/b)^2 = 1 с центром в начале координат.

    Параметризация: x = s*a*cosh(t), y = b*sinh(t), где s = 1 для правой
    ветви и s = -1 для левой.
    """

    def __init__(self, a: float, b: float, branch_sign: int = 1) -> None:
        """Задать параметры и ветвь гиперболы.

        Args:
            a: Параметр a, положительное конечное число.
            b: Параметр b, положительное конечное число.
            branch_sign: Знак ветви: 1 (правая) или -1 (левая).

        Raises:
            ValueError: Если параметры или знак ветви недопустимы.
        """
        if not (isfinite(a) and isfinite(b) and a > 0.0 and b > 0.0):
            raise ValueError("Параметры a и b должны быть положительными конечными числами.")
        if branch_sign not in (-1, 1):
            raise ValueError("Знак ветви должен быть равен 1 или -1.")

        self._a: float = a
        self._b: float = b
        self._branch_sign: int = branch_sign

    def __call__(self, t: float) -> Vector2D:
        """Вернуть точку гиперболы для параметра t."""
        return Vector2D(
            self._branch_sign * self._a * cosh(t),
            self._b * sinh(t),
        )


def _read_branch_sign() -> int:
    """Прочитать знак ветви: 1 или -1, повторяя запрос при ошибке."""
    while True:
        text = input("Знак ветви (1 - правая, -1 - левая) = ").strip()
        if text in ("1", "-1"):
            return int(text)
        print("Введите 1 или -1.")


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    """Создать гиперболу по параметрам и знаку ветви из консоли."""

    def from_console(self) -> HyperbolicTrajectory:
        """Прочитать положительные a, b и знак ветви.

        Returns:
            Гиперболическая траектория.
        """
        a = read_float("Параметр a = ", positive=True)
        b = read_float("Параметр b = ", positive=True)
        branch_sign = _read_branch_sign()
        return HyperbolicTrajectory(a, b, branch_sign)
