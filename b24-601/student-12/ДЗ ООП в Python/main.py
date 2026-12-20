from math import pi

# Задание 1. Для прямоугольника нужны ширина и высота, для круга — радиус.
# Площадь прямоугольника равна произведению сторон, площадь круга равна πr².
# Периметр прямоугольника равен удвоенной сумме сторон, длина окружности — 2πr.
# Площадь можно получить вызовами rectangle.area() и circle.area().


class Shape:
    def area(self) -> float:
        raise NotImplementedError("Нужно определить метод area()")

    def __str__(self) -> str:
        return type(self).__name__


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        if not (width > 0 and height > 0):
            raise ValueError("Стороны должны быть положительными")
        self._width = width
        self._height = height

    def area(self) -> float:
        return self._width * self._height

    def perimeter(self) -> float:
        return 2 * (self._width + self._height)

    def scale(self, factor: float) -> None:
        # Сначала проверяю коэффициент, чтобы при ошибке размеры не поменялись.
        if not factor > 0:
            raise ValueError("Коэффициент должен быть положительным")
        self._width *= factor
        self._height *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} ({self._width} × {self._height})"


class Circle(Shape):
    def __init__(self, radius: float):
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")
        self._radius = radius

    def area(self) -> float:
        return pi * self._radius ** 2

    def perimeter(self) -> float:
        return 2 * pi * self._radius

    def __str__(self) -> str:
        return f"{super().__str__()} (радиус {self._radius})"


class Triangle(Shape):
    def __init__(self, base: float, height: float):
        if not (base > 0 and height > 0):
            raise ValueError("Основание и высота должны быть положительными")
        self._base = base
        self._height = height

    def area(self) -> float:
        return self._base * self._height / 2

    def __str__(self) -> str:
        return f"{super().__str__()} (основание {self._base}, высота {self._height})"


def print_all_areas(shapes: list[Shape]) -> None:
    # У каждой фигуры свой метод area(), поэтому проверять тип не нужно.
    for shape in shapes:
        print(f"{shape} — площадь {shape.area()}")


if __name__ == "__main__":
    print("Задание 2. Площадь и периметр")
    first = Rectangle(2, 6)
    second = Rectangle(4, 5)
    print(first.area(), first.perimeter())    # self — first
    print(second.area(), second.perimeter())  # self — second

    print("Задание 3. Масштабирование")
    rectangle = Rectangle(3, 4)
    # Обе стороны удвоятся, значит, площадь вырастет в 4 раза.
    rectangle.scale(2)
    print(rectangle.area(), rectangle.perimeter())
    try:
        rectangle.scale(0)
    except ValueError as error:
        print(error)
    print(rectangle.area(), rectangle.perimeter())

    print("Задание 4. Треугольник")
    triangle = Triangle(6, 4)
    print(triangle)
    print(triangle.area())

    print("Задание 5. Площади двух фигур")
    shapes = [Rectangle(3, 4), Circle(1)]
    print_all_areas(shapes)

    print("После добавления треугольника")
    shapes.append(triangle)
    print_all_areas(shapes)
