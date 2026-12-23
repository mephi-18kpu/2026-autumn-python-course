from math import pi


class Shape:
    """Геометрическая фигура, для которой можно вычислить площадь."""

    def area(self) -> float:
        raise NotImplementedError("Подкласс должен определить метод area()")

    def __str__(self) -> str:
        return type(self).__name__


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")
        self._width = width
        self._height = height

    def area(self) -> float:
        return self._width * self._height

    def __str__(self) -> str:
        return f"{super().__str__()} ({self._width} × {self._height})"


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")
        self._radius = radius

    def area(self) -> float:
        return pi * self._radius**2

    def __str__(self) -> str:
        return f"{super().__str__()} (радиус {self._radius})"


class Triangle(Shape):
    def __init__(self, base: float, height: float) -> None:
        if not (base > 0 and height > 0):
            raise ValueError("Основание и высота должны быть положительными")
        self._base = base
        self._height = height

    def area(self) -> float:
        return 0.5 * self._base * self._height

    def __str__(self) -> str:
        return f"{super().__str__()} (основание {self._base}, высота {self._height})"


def print_all_areas(shapes: list[Shape]) -> None:
    """Вывести строковое представление и площадь для каждой фигуры."""
    for shape in shapes:
        print(f"{shape} — площадь {shape.area()}")


shapes = [Rectangle(3, 4), Circle(1)]
print_all_areas(shapes)

print("---")

shapes.append(Triangle(6, 4))
print_all_areas(shapes)
