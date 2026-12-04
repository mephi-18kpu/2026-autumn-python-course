import math
from base_trajectory import Trajectory, TrajectoryFactory
from vector import Vector2D


class HyperbolicTrajectory(Trajectory):

    def __init__(self, a: float, b: float, branch: int):
        if a <= 0 or b <= 0:
            raise ValueError("Параметры a и b должны быть строго положительными")
        if branch not in (-1, 1):
            raise ValueError("Знак ветви (branch) должен быть равен 1 или -1")

        self._a = float(a)
        self._b = float(b)
        self._branch = branch

    def __call__(self, t: float, *args, **kwargs) -> Vector2D:

        x = self._branch * self._a * math.cosh(t)
        y = self._b * math.sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):

    @classmethod
    def from_console(cls) -> Trajectory:
        print("=== Создание Гиперболы ===")

        a = float(input("Введите параметр a (> 0): "))
        b = float(input("Введите параметр b (> 0): "))
        branch = int(input("Введите знак ветви (1 для правой, -1 для левой): "))

        return HyperbolicTrajectory(a, b, branch)
