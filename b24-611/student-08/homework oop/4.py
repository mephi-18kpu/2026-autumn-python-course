from math import pi


class Shape:
    """Геометрическая фигура, для которой можно вычислить площадь."""

    def area(self) -> float:
        raise NotImplementedError("Подкласс должен определить метод area()")

    def __str__(self) -> str:
        return type(self).__name__


class Rectangle(Shape):
    """Прямоугольник с заданными шириной и высотой."""

    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")

        self._width: float = width
        self._height: float = height

    def area(self) -> float:
        return self._width * self._height

    def __str__(self) -> str:
        shape_name = super().__str__()
        return f"{shape_name} ({self._width} × {self._height})"


class Circle(Shape):
    """Круг с заданным радиусом."""

    def __init__(self, radius: float) -> None:
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")

        self._radius: float = radius

    def area(self) -> float:
        return pi * self._radius**2

    def __str__(self) -> str:
        shape_name = super().__str__()
        return f"{shape_name} (радиус {self._radius})"


class Triangle(Shape):
    """Треугольник с заданными основанием и высотой."""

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


triangle = Triangle(6, 4)
print(triangle)        # Triangle (основание 6, высота 4)
print(triangle.area())   # 12.0
