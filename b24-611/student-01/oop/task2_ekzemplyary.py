class Rectangle:
    """Прямоугольник с заданными шириной и высотой."""

    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")

        self._shirina: float = width
        self._vysota: float = height

    def area(self) -> float:
        """Вернуть площадь прямоугольника."""
        return self._shirina * self._vysota

    def perimeter(self) -> float:
        """Вернуть периметр прямоугольника."""
        return 2 * (self._shirina + self._vysota)


perviy_pryamougolnik = Rectangle(2, 6)
vtoroy_pryamougolnik = Rectangle(4, 5)

print(perviy_pryamougolnik.area(), perviy_pryamougolnik.perimeter())
print(vtoroy_pryamougolnik.area(), vtoroy_pryamougolnik.perimeter())
