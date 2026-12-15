class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")

        self._width: float = width
        self._height: float = height

    def area(self) -> float:
        return self._width * self._height

    def perimeter(self) -> float:
        return 2 * (self._width + self._height)

first_rectangle = Rectangle(2, 6)
second_rectangle = Rectangle(4, 5)

print(first_rectangle.area())
print(second_rectangle.area())

print(first_rectangle.perimeter())
print(second_rectangle.perimeterarea())
