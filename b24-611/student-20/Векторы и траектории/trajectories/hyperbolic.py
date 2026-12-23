import math

from .base import Trajectory, TrajectoryFactory, read_positive


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a: float, b: float, branch: int):
        if a <= 0 or b <= 0:
            raise ValueError("Параметры a и b должны быть положительными")
        if branch not in (1, -1):
            raise ValueError("Знак ветви должен быть 1 или -1")
        self.a, self.b, self.branch = a, b, branch

    def point(self, t):
        return (self.branch * self.a * math.cosh(t),
                self.b * math.sinh(t))


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        print("Гипербола")
        a = read_positive("a: ")
        b = read_positive("b: ")
        branch = int(input("Ветвь (1 - правая, -1 - левая): "))
        return HyperbolicTrajectory(a, b, branch)
