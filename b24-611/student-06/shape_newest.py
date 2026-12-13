#Гит не даёт редактировать файл shape.py, поэтому пришлось пересоздать
from abc import ABC, abstractmethod
import numpy as np


class Shape:
    def __init__(self):
       raise TypeError("Нельзя напрямую создавать экземпляры класса Shape")

    def __str__(self) -> str:
        return type(self).__name__

    def area(self) -> float:
        pass

    def perimeter(self) -> float:
        pass

    def scale(self, factor: float):
        pass

class Rechtangle(Shape):
    def __init__(self, width: float, height: float):
        if width<0 or height<0:
            raise ValueError("Нельзя задавать отрицательные параметры прямоугольника")
        self._width=width
        self._height=height

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"| width = {self._width}\n"
                f"| height = {self._height}\n")

    def area(self) -> float:
        return float(self._width * self._height)

    def perimeter(self) -> float:
        return float(2*self._width + 2* self._height)

    def scale(self, factor: float) -> None:
        if factor < 0:
            raise ValueError ("Коэффициент преобразования должен быть положительным, получено {factor}")
        else:
            self._width *= factor
            self._height *= factor


class Circle(Shape):
    def __init__(self, radius: float):
        if radius<0:
            raise ValueError("Нельзя задавать отрицательный радиус")
        self._radius=radius

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"| radius = {self._radius}\n")

    def area(self) -> float:
        return float(np.pi*self._radius**2)

    def perimeter(self) -> float:
        return float(2*np.pi*self._radius)


class Triangle(Shape):
    def __init__(self, base:float, height:float):
        if base < 0 or height < 0:
            raise ValueError ("Нельзя задавать отрицательное основание или высоту")
        self._base=base
        self._height=height

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"| base = {self._base}\n"
                f"| height = {self._height}\n")

    def area(self) -> float:
        return float(self._base*self._height/2)

def calc_sum_perimeter(shapes: list[Shape]) -> float:
    total_perimeter = 0.0
    for shape in shapes:
        total_perimeter = total_perimeter + shape.perimeter()
    return total_perimeter

def print_all_areas(shapes: list[Shape]) -> None:
    for shape in shapes:
        print(shape.area())

shape_list = [
    Rechtangle(2,5),
    Circle(3),
    Triangle(3,4),
]

print_all_areas(shape_list)
