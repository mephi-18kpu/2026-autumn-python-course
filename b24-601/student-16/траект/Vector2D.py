from __future__ import annotations

from math import hypot
from types import NotImplementedType
from typing import TypeAlias

Number: TypeAlias = int | float


def _is_real_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class Vector2D:
    DIMENSION = 2
    __slots__ = ("_x", "_y")

    def __init__(self, x: Number, y: Number) -> None:
        if not (_is_real_number(x) and _is_real_number(y)):
            raise TypeError("Координаты вектора должны быть числами (int или float).")
        self._x: Number = x
        self._y: Number = y

    @classmethod
    def from_points(
        cls,
        start: tuple[Number, Number],
        end: tuple[Number, Number],
    ) -> Vector2D:
        start_x, start_y = start
        end_x, end_y = end
        return cls(end_x - start_x, end_y - start_y)

    @property
    def x(self) -> Number:
        return self._x

    @property
    def y(self) -> Number:
        return self._y

    def __getitem__(self, key: int | str) -> Number:
        index = self._normalize_index(key, self.DIMENSION)
        return self._x if index == 0 else self._y

    def __setitem__(self, key: int | str, value: Number) -> None:
        if not _is_real_number(value):
            raise TypeError("Значение компоненты должно быть числом (int или float).")
        index = self._normalize_index(key, self.DIMENSION)
        if index == 0:
            self._x = value
        else:
            self._y = value

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._x!r}, {self._y!r})"

    def __eq__(self, other: object) -> bool | NotImplementedType:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self._x == other._x and self._y == other._y

    def __neg__(self) -> Vector2D:
        return type(self)(-self._x, -self._y)

    def __add__(self, other: Vector2D) -> Vector2D | NotImplementedType:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return type(self)(self._x + other._x, self._y + other._y)

    def __sub__(self, other: Vector2D) -> Vector2D | NotImplementedType:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return type(self)(self._x - other._x, self._y - other._y)

    def __mul__(self, scalar: Number) -> Vector2D | NotImplementedType:
        if not _is_real_number(scalar):
            return NotImplemented
        return type(self)(self._x * scalar, self._y * scalar)

    def __rmul__(self, scalar: Number) -> Vector2D | NotImplementedType:
        return self.__mul__(scalar)

    def __abs__(self) -> float:
        return hypot(self._x, self._y)

    def dot(self, other: Vector2D) -> Number:
        if not isinstance(other, Vector2D):
            raise TypeError("Аргумент dot должен быть экземпляром Vector2D.")
        return self._x * other._x + self._y * other._y

    def __matmul__(self, other: Vector2D) -> Number | NotImplementedType:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.dot(other)

    @staticmethod
    def _normalize_index(key: int | str, size: int) -> int:
        if isinstance(key, str):
            axis_map = {"x": 0, "y": 1}
            if key not in axis_map:
                raise KeyError(
                    f"У вектора есть только компоненты x и y. Получен ключ {key!r}"
                )
            index = axis_map[key]
        elif isinstance(key, int) and not isinstance(key, bool):
            index = key
        else:
            raise TypeError("Ключ должен быть целым индексом или именем компоненты")

        if index < 0:
            index += size
        if not 0 <= index < size:
            raise IndexError("Индекс компоненты вне диапазона")
        return index


def main() -> None:
    v = Vector2D.from_points((1, 2), (4, 6))
    w = Vector2D(1, 2)

    print(repr(v))
    print(v + w)
    print(v - w)
    print(-v)
    print(v * 2)
    print(2 * v)
    print(abs(v))
    print(v.dot(w))
    print(v @ w)
    print(v == Vector2D(3, 4))

    print(v[-1])
    v[-1] = 7
    print(v.y)

    v["x"] = 2
    print(v["x"])


if __name__ == "__main__":
    main()
