import math
# area() — площадь (прямоугольник: ширина * высота; круг: π * радиус²)
# perimeter() — периметр (прямоугольник: 2*(ширина+высота); круг: 2*π*paдиуc)

class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


# Создаём два прямоугольника
rect1 = Rectangle(2, 6)
rect2 = Rectangle(4, 5)

print(f"Прямоугольник 2x6:")
print(f"  Площадь: {rect1.area()}")
print(f"  Периметр: {rect1.perimeter()}")

print(f"\nПрямоугольник 4x5:")
print(f"  Площадь: {rect2.area()}")
print(f"  Периметр: {rect2.perimeter()}")


def scale(self, factor: float) -> None:
    if factor <= 0:
        raise ValueError("Коэффициент должен быть положительным")
    self.width *= factor
    self.height *= factor


Rectangle.scale = scale

rect = Rectangle(3, 4)
print(f"До: площадь={rect.area()}, периметр={rect.perimeter()}")  # 12, 14

rect.scale(2)
print(f"После scale(2): площадь={rect.area()}, периметр={rect.perimeter()}")  # 48, 28

try:
    rect.scale(0)
except ValueError as e:
    print(f"Ошибка при scale(0): {e}")

print(f"После ошибки: площадь={rect.area()}, периметр={rect.perimeter()}")


class Shape:

    def __str__(self):
        return self.__class__.__name__


class Triangle(Shape):

    def __init__(self, base, height):
        if base <= 0 or height <= 0:
            raise ValueError("Основание и высота должны быть положительными")
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

    def __str__(self):
        base_str = super().__str__()
        return f"{base_str}(основание={self.base}, высота={self.height})"

triangle = Triangle(6, 4)
print(triangle)
print(f"Площадь: {triangle.area()}")

class Circle(Shape):

    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def __str__(self):
        return f"{super().__str__}(радиус={self.radius})"


class Rectangle(Shape):
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Размеры должны быть положительными")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def scale(self, factor: float) -> None:
        if factor <= 0:
            raise ValueError("Коэффициент должен быть положительным")
        self.width *= factor
        self.height *= factor

    def __str__(self):
        return f"{super().__str__}(ширина={self.width}, высота={self.height})"


def print_all_areas(shapes: list) -> None:
    for shape in shapes:
        print(f"{shape}: площадь={shape.area()}")


shapes = [
    Rectangle(3, 4),
    Circle(5),
    Triangle(6, 4)
]

print_all_areas(shapes)