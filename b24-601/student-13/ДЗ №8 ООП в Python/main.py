import math


def positive(value):
    if value > 0:
        return value
    raise ValueError("Значение должно быть больше нуля")


class Shape:
    def area(self) -> float:
        raise NotImplementedError

    def __str__(self):
        return self.__class__.__name__


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = positive(width)
        self.height = positive(height)

    def __str__(self):
        return f"{super().__str__()} ({self.width} × {self.height})"

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return (self.width + self.height) * 2

    def scale(self, factor: float) -> None:
        positive(factor)
        self.width *= factor
        self.height *= factor


class Circle(Shape):
    def __init__(self, radius):
        self.radius = positive(radius)

    def __str__(self):
        return f"{super().__str__()} (радиус {self.radius})"

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = positive(base)
        self.height = positive(height)

    def __str__(self):
        name = super().__str__()
        return f"{name} (основание {self.base}, высота {self.height})"

    def area(self) -> float:
        return 0.5 * self.base * self.height


def print_all_areas(shapes: list[Shape]) -> None:
    for item in shapes:
        print(item, "— площадь", item.area())


def show_rectangle(rect):
    print(f"{rect} — площадь {rect.area()}, периметр {rect.perimeter()}")


def main():
    small = Rectangle(2, 6)
    large = Rectangle(4, 5)
    show_rectangle(small)
    show_rectangle(large)

    rect = Rectangle(3, 4)
    for factor in (2, 0):
        try:
            rect.scale(factor)
        except ValueError as error:
            print(error)
        show_rectangle(rect)

    triangle = Triangle(6, 4)
    print(triangle)
    print(triangle.area())

    figures = [Rectangle(3, 4), Circle(1)]
    print_all_areas(figures)
    figures.append(triangle)
    print_all_areas(figures)


if __name__ == "__main__":
    main()
