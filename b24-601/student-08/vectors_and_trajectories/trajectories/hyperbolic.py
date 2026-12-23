from math import cosh, sinh, isfinite
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a, b, branch=1):
        if not (isfinite(a) and isfinite(b) and a > 0 and b > 0):
            raise ValueError("Параметры должны быть положительными")

        if branch not in (-1, 1):
            raise ValueError("Знак ветви должен быть 1 или -1")

        self._a = a
        self._b = b
        self._branch = branch

    def __call__(self, t):
        return Vector2D(
            self._branch * self._a * cosh(t),
            self._b * sinh(t)
        )


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        while True:
            try:
                a = float(input("Параметр гиперболы a = "))
                b = float(input("Параметр гиперболы b = "))
                branch = int(input("Знак ветви (1 или -1) = "))

                return HyperbolicTrajectory(a, b, branch)

            except ValueError as error:
                print(f"Повторите ввод. {error}")
