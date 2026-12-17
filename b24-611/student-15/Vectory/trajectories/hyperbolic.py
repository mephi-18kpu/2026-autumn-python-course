# System imports
from math import cosh, isfinite, sinh

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class HyperbolicTrajectory(Trajectory):


    def __init__(self, a: float, b: float, branch_sign: int = 1) -> None:

        if not (isfinite(a) and a > 0 and isfinite(b) and b > 0):
            raise ValueError("Параметры a и b должны быть положительными конечными числами.")
        if branch_sign not in (-1, 1):
            raise ValueError("Знак ветви должен быть равен 1 или -1.")

        self._a: float = a
        self._b: float = b
        self._branch_sign: int = branch_sign

    def __call__(self, t: float) -> Vector2D:
        x = self._branch_sign * self._a * cosh(t)
        y = self._b * sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):


    def from_console(self) -> HyperbolicTrajectory:
        while True:
            try:
                a = float(input("Параметр гиперболы a = "))
                b = float(input("Параметр гиперболы b = "))
                sign = int(input("Знак ветви (1 или -1) = "))
                return HyperbolicTrajectory(a, b, branch_sign=sign)
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
