"""Самостоятельные задания по объектно-ориентированному программированию."""

# System imports
from math import pi

# External imports

# User imports

#############################################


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
            raise ValueError("Коэффициент должен быть положительным")

        self._width *= factor
        self._height *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} ({self._width} × {self._height})"


class Circle(Shape):

    def __init__(self, radius: float) -> None:
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")

        self._radius: float = radius

    def area(self) -> float:
        return pi * self._radius ** 2

    def perimeter(self) -> float:
        return 2 * pi * self._radius

    def __str__(self) -> str:
        return f"{super().__str__()} (радиус {self._radius})"


class Triangle(Shape):

    def __init__(self, base: float, height: float) -> None:
        if not (base > 0 and height > 0):
            raise ValueError("Основание и высота должны быть положительными")

        self._base: float = base
        self._height: float = height

    def area(self) -> float:
        return self._base * self._height / 2

    def __str__(self) -> str:
        return f"{super().__str__()} (основание {self._base}, высота {self._height})"


def print_all_areas(shapes: list[Shape]) -> None:
    for shape in shapes:
        print(f"{shape} — площадь {shape.area()}")


def main() -> None:
    # Задание 1. Состояние и операции фигур.
    # Прямоугольник хранит ширину и высоту, круг хранит радиус.
    # Площадь: width * height и pi * radius ** 2.
    # Периметр: 2 * (width + height) и 2 * pi * radius.
    print("Задание 1")
    rectangle = Rectangle(3, 4)
    circle = Circle(1)
    print(rectangle.area())
    print(circle.area())

    # Задание 2. self получает экземпляр, у которого вызывается метод.
    print("\nЗадание 2")
    first = Rectangle(2, 6)
    second = Rectangle(4, 5)
    print(f"{first} — площадь {first.area()}, периметр {first.perimeter()}")
    print(f"{second} — площадь {second.area()}, периметр {second.perimeter()}")

    # Задание 3. Проверка масштабирования через публичные методы.
    print("\nЗадание 3")
    rectangle.scale(2)
    print(f"Площадь {rectangle.area()}, периметр {rectangle.perimeter()}")

    try:
        rectangle.scale(0)
    except ValueError as error:
        print(error)

    print(f"Площадь {rectangle.area()}, периметр {rectangle.perimeter()}")

    # Задание 4. Подкласс Triangle.
    print("\nЗадание 4")
    triangle = Triangle(6, 4)
    print(triangle)
    print(f"Площадь: {triangle.area()}")

    # Задание 5. Полиморфизм.
    print("\nЗадание 5")
    shapes: list[Shape] = [Rectangle(3, 4), Circle(1)]
    print_all_areas(shapes)

    shapes.append(triangle)
    print("\nПосле добавления треугольника:")
    print_all_areas(shapes)


if __name__ == "__main__":
    main()
