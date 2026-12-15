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

    def scale(self, factor: float) -> None:
        if not factor > 0:
            raise ValueError("Фактор должен быть положительным")

        self._width *= factor
        self._height *= factor

r = Rectangle(3, 4)

r.scale(2)

print(r.area())
print(r.perimeter())

try:
    r.scale(0)
except ValueError as e:
    print(e)

print(r.area())
print(r.perimeter())
