from math import pi


class Shape:
    def area(self) -> float:
        raise NotImplementedError("Подкласс должен определить метод area()")

    def __str__(self) -> str:
        return type(self).__name__


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")

        self._width: float = width
        self._height: float = height

    def area(self) -> float:
        return self._width * self._height

    def perimeter(self) -> float:
        return 2 * (self._width + self._height)

    def scale(self, factor: float) -> None:
        if not factor > 0:
            raise ValueError("Коэффициент масштабирования должен быть положительным")

        self._width *= factor
        self._height *= factor

    def __str__(self) -> str:
        shape_name = super().__str__()
        return f"{shape_name} ({self._width} × {self._height})"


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
        return self._base * self._height / 2

    def __str__(self) -> str:
        shape_name = super().__str__()
        return f"{shape_name} (основание {self._base}, высота {self._height})"


def print_all_areas(shapes: list[Shape]) -> None:
    for shape in shapes:
        print(f"{shape} — площадь {shape.area()}")


def main() -> None:
    print("Задание 2")
    first = Rectangle(2, 6)
    second = Rectangle(4, 5)
    for rect in (first, second):
        print(f"{rect}: площадь {rect.area()}, периметр {rect.perimeter()}")

    print("\nЗадание 3")
    rect = Rectangle(3, 4)
    rect.scale(2)
    print(f"после scale(2): площадь {rect.area()}, периметр {rect.perimeter()}")
    try:
        rect.scale(0)
    except ValueError as e:
        print(f"scale(0) -> ValueError: {e}")
    print(f"после scale(0): площадь {rect.area()}, периметр {rect.perimeter()}")

    print("\nЗадание 4")
    triangle = Triangle(6, 4)
    print(triangle)
    print(triangle.area())

    print("\nЗадание 5")
    shapes = [Rectangle(3, 4), Circle(1)]
    print_all_areas(shapes)
    print("--- с треугольником ---")
    shapes.append(triangle)
    print_all_areas(shapes)


if __name__ == "__main__":
    main()
