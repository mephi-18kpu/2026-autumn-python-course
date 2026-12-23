import math

from .base import Trajectory, TrajectoryFactory, read_positive


class EllipticTrajectory(Trajectory):
    def __init__(self, x0: float, y0: float, a: float, b: float):
        if a <= 0 or b <= 0:
            raise ValueError("Полуоси должны быть положительными")
        self.x0, self.y0, self.a, self.b = x0, y0, a, b

    def point(self, t):
        return (self.x0 + self.a * math.cos(t),
                self.y0 + self.b * math.sin(t))


class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        print("Эллипс")
        x0 = float(input("x центра: "))
        y0 = float(input("y центра: "))
        a = read_positive("Полуось a: ")
        b = read_positive("Полуось b: ")
        return EllipticTrajectory(x0, y0, a, b)
