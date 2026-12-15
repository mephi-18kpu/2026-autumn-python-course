
from math import pi

class Shape:

    def area(self) -> float:
        raise NotImplementedError("Подкласс должен определить метод area()")

    def __str__(self) -> str:
        return type(self).__name__

class Circle(Shape):

    def __init__(self, radius: float) -> None:
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")

        self._radius: float = radius

    def area(self) -> float:
        return pi * self._radius ** 2

    def __str__(self) -> str:
        shape_name = super().__str__()
        return f"{shape_name} (радиус {self._radius})"

class Triangle(Shape):

    def __init__(self, base: float, height: float) -> None:
        if not (base > 0 and height > 0):
            raise ValueError("Основание и высота должны быть положительными")

        self._base: float = base
        self._height: float = height

    def area(self) -> float:
        return 0.5 * self._base * self._height

    def __str__(self) -> str:
        shape_name = super().__str__()
        return f"{shape_name} (основание {self._base}, высота {self._height})"

a = Shape()
print(a)

b = Circle(15)
print(b)
print(b.area())

triangle = Triangle(6, 4)
print(triangle)
print(triangle.area())
