from .base import Trajectory, TrajectoryFactory


class ParabolicTrajectory(Trajectory):
    """y = a*x^2 + b*x + c, параметр t = x."""

    def __init__(self, a: float, b: float, c: float):
        self.a, self.b, self.c = a, b, c

    def point(self, t):
        return t, self.a * t**2 + self.b * t + self.c


class ParabolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        print("Парабола y = a*x^2 + b*x + c")
        a = float(input("a: "))
        b = float(input("b: "))
        c = float(input("c: "))
        return ParabolicTrajectory(a, b, c)
