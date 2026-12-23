from math import pi


# 1. Для прямоугольника нужны ширина и высота, для круга — радиус.
# Площадь: ширина × высота или πr². Вызовы: first.area() и circle.area().
# Длина границы: удвоенная сумма сторон или длина окружности 2πr.
class Shape:
    def area(self) -> float:
        raise NotImplementedError("Определите площадь фигуры")

    def __str__(self) -> str:
        return type(self).__name__


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Стороны должны быть положительными")
        self._width = width
        self._height = height

    def area(self) -> float:
        return self._width * self._height

    def perimeter(self) -> float:
        return 2 * (self._width + self._height)

    def scale(self, factor: float) -> None:
        if not factor > 0:
            raise ValueError("Коэффициент должен быть положительным")
        self._width *= factor
        self._height *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} ({self._width} × {self._height})"


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")
        self._radius = radius

    def area(self) -> float:
        return pi * self._radius ** 2

    def __str__(self) -> str:
        return f"{super().__str__()} (радиус {self._radius})"


class Triangle(Shape):
    def __init__(self, base: float, height: float) -> None:
        if not (base > 0 and height > 0):
            raise ValueError("Основание и высота должны быть положительными")
        self._base = base
        self._height = height

    def area(self) -> float:
        return self._base * self._height / 2

    def __str__(self) -> str:
        return f"{super().__str__()} (основание {self._base}, высота {self._height})"


def print_all_areas(shapes: list[Shape]) -> None:
    for shape in shapes:
        print(f"{shape} — площадь {shape.area()}")


if __name__ == "__main__":
    first = Rectangle(2, 6)
    second = Rectangle(4, 5)
    print(first.area(), first.perimeter())    # self — first
    print(second.area(), second.perimeter())  # self — second

    rectangle = Rectangle(3, 4)
    rectangle.scale(2)
    print(rectangle.area(), rectangle.perimeter())
    try:
        rectangle.scale(0)
    except ValueError as error:
        print(error)
    print(rectangle.area(), rectangle.perimeter())

    triangle = Triangle(6, 4)
    print(triangle)
    print(triangle.area())
    circle = Circle(1)
    shapes = [Rectangle(3, 4), circle]
    print_all_areas(shapes)
    shapes.append(triangle)
    print_all_areas(shapes)
