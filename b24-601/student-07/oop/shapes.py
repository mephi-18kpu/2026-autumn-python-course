from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    def __str__(self):
        return type(self).__name__

class Rectangle(Shape):
    def __init__(self, width, height):
        if not width > 0 or not height > 0:
            raise ValueError('Размеры должны быть положительными')
        self._width, self._height = width, height

    def area(self):
        return self._width * self._height

    def perimeter(self):
        return 2 * self._width + 2 * self._height

    def scale(self, factor: float) -> None:
        if not factor > 0:
            raise ValueError('Коэффициент должен быть положительным')
        self._width *= factor
        self._height *= factor

    def __str__(self):
        return f'{super().__str__()}({self._width}, {self._height})'

class Circle(Shape):
    def __init__(self, radius):
        if not radius > 0:
            raise ValueError('Радиус должен быть положительным')
        self._radius = radius

    def area(self):
        return pi * self._radius ** 2

    def perimeter(self):
        return 2 * pi * self._radius

    def __str__(self):
        return f'{super().__str__()}({self._radius})'

class Triangle(Shape):
    def __init__(self, base, height):
        if not base > 0 or not height > 0:
            raise ValueError('Размеры должны быть положительными')
        self._base, self._height = base, height

    def area(self):
        return 0.5 * self._base * self._height

    def __str__(self):
        return f'{super().__str__()}({self._base}, {self._height})'


def print_all_areas(shapes: list[Shape]) -> None:
    for shape in shapes:
        area = shape.area()
        print(f'{shape}: площадь = {area}')


def main():
    rectangles = [Rectangle(2, 6), Rectangle(4, 5)]
    for r in rectangles:
        print(r, r.area(), r.perimeter())
    r = Rectangle(3,4)
    r.scale(2)
    print(r.area(), r.perimeter())
    try:
        r.scale(0)
    except ValueError as error:
        print(error)
    print(r.area(), r.perimeter())
    triangle = Triangle(6,4)
    print(triangle, triangle.area())
    shapes = [Rectangle(3,4), Circle(2)]
    print_all_areas(shapes)
    shapes.append(triangle)
    print_all_areas(shapes)

if __name__ == '__main__':
    main()
