from dataclasses import dataclass


@dataclass
class Vector2D:
    x: float
    y: float

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Vector2D(x, y)

    def __mul__(self, factor):
        return Vector2D(factor * self.x, factor * self.y)

    def __rmul__(self, factor):
        return self * factor
