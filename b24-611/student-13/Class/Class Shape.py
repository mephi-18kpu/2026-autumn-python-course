import numpy as np

class Shape:
    def __init__(self):
        raise TypeError("нельзя напрямую создавать экземпляры")

    def __str__(self) -> str:
        return type(self).__name__

    def area(self) -> float|int:
        pass

    def perimetr(self) -> float:
        pass

class Rectangle(Shape):
    def __init__(self, widht: float|int, height: float|int):
        if widht < 0 or height < 0:
            raise ValueError("отрицательная длина")
        self._widht = widht
        self._height = height

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"| wight = {self._widht}\n"
                f"| height = {self._height}\n")

    def area(self) -> float|int:
        return (self._widht * self._height)

    def perimetr(self) -> float:
        return 2 * (self._widht + self._height)

    def scale(self, factor: float) -> None:
        if factor <= 0:
            raise ValueError("отрицательный коэффициент")
        self._widht = self._widht * factor
        self._height = self._height * factor



class Circle(Shape):
    def __init__(self, radius: float|int):
        if radius < 0:
            raise ValueError("отрицательная длина")
        self._radius = radius


    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"| radius = {self._radius}\n")

    def area(self) -> float|int:
        return np.pi * self._radius ** 2

    def perimetr(self) -> float:
        return 2 * np.pi * self._radius


class Triangle(Shape):
    def __init__(self, widht: float | int, height: float | int):
        if widht < 0 or height < 0:
            raise ValueError("отрицательная длина")
        self._widht = widht
        self._height = height

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"| wight = {self._widht}\n"
                f"| height = {self._height}\n")

    def area(self) -> float | int:
        return (self._widht * self._height) / 2

    def perimetr(self) -> float:
        pass


def summ_perimetr(l: list) -> float|int:
    total = 0
    for i in l:
        total += i.perimetr()
    return total

def summ_area(l: list) -> float|int:
    total = 0
    for i in l:
        total += i.area()
    return total

def print_all_areas(shapes: list[Shape]) -> None:
    for i in shapes:
        print(i)
        print(f"Периметр: {i.perimetr()}")
        print(f"Площадь: {i.area()}\n")


rectangle = Rectangle(3, 5)
circle = Circle(5)
triangle = Triangle(3, 6)

l = []
l.append(rectangle)
l.append(circle)
l.append(triangle)

print_all_areas(l)

#print(triangle)
#print(triangle.area())

#print(rectangle.perimetr())
#rectangle.scale(3)
#print(rectangle.perimetr())

#try:
    #rectangle.scale(0)
#except ValueError as error:
    #print(f"Введите число > 0 ({error})")

#print(rectangle.perimetr())
