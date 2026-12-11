import math


class EllipticTrajectory:

    def __init__(self, cx, cy, a, b):
        self.cx = cx  # центр x
        self.cy = cy  # центр y
        self.a = a  # полуось a
        self.b = b  # полуось b

    def get_point(self, t):
        x = self.cx + self.a * math.cos(t)
        y = self.cy + self.b * math.sin(t)
        return (x, y)

    @classmethod
    def from_console(cls):
        cx = float(input("Координата центра x: "))
        cy = float(input("Координата центра y: "))
        a = float(input("Полуось a: "))
        b = float(input("Полуось b: "))
        return cls(cx, cy, a, b)


class EllipticTrajectoryFactory:

    @staticmethod
    def create(cx, cy, a, b):
        return EllipticTrajectory(cx, cy, a, b)

    @staticmethod
    def from_console():
        return EllipticTrajectory.from_console()