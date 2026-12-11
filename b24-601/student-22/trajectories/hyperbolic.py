import math


class HyperbolicTrajectory:

    def __init__(self, a, b, branch):
        self.a = a  # параметр a
        self.b = b  # параметр b
        self.branch = branch  # 1 или -1 (ветвь)

    def get_point(self, t):
        x = self.branch * self.a * math.cosh(t)
        y = self.b * math.sinh(t)
        return (x, y)

    @classmethod
    def from_console(cls):
        a = float(input("Параметр a: "))
        b = float(input("Параметр b: "))
        branch = int(input("Ветвь (1 или -1): "))
        return cls(a, b, branch)


class HyperbolicTrajectoryFactory:

    @staticmethod
    def create(a, b, branch):
        return HyperbolicTrajectory(a, b, branch)

    @staticmethod
    def from_console():
        return HyperbolicTrajectory.from_console()