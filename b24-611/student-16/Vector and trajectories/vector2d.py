from math import hypot
from types import NotImplementedType

class Vector2D:

    DIMENSION = 2
    
    def __init__(self, x: float | int, y: float | int) -> None:
        self._y = y
        self._x = x

    @classmethod
    def from_points(cls, start: tuple[float | int, float | int], end: tuple[float | int, float | int]) -> "Vector2D":

        start_x, start_y = start
        end_x, end_y = end

        return cls(end_x - start_x, end_y - start_y)

    @property
    def x(self) -> float | int:
        return self._x
    @property
    def y(self) -> float | int:
        return self._y

    def __getitem__(self, key: int | str) -> float | int:
        index = self._normalize_index(key, Vector2D.DIMENSION)

        if index == 0:
            return self._x
        return self._y

    def __setitem__(self, key: int | str, value: float | int) -> None:
        index = self._normalize_index(key, Vector2D.DIMENSION)

        if index == 0:
            self._x = value
        else:
            self._y = value


    def __repr__(self) -> str:
        return f"Vector2D({self._x!r}, {self._y!r})"


    def __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self._x + other._x, self._y + other._y)


    def __mul__(self, scalar: float | int) -> "Vector2D":

        if not isinstance(scalar, float | int):
            return NotImplemented
        return Vector2D(self._x * scalar, self._y * scalar)


    def __rmul__(self, scalar: float | int) ->  "Vector2D":
        return self.__mul__(scalar)


    def __abs__(self) -> float:
        return hypot(self._x, self._y)


    def dot(self, other: "Vector2D") -> float | int:
        return self._x * other._x + self._y * other._y

    def __matmul__(self, other: "Vector2D") -> float | int:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.dot(other)

    @staticmethod
    def _normalize_index(key: int | str, size: int) -> int:

        if isinstance(key, str):
            if key == "x":
                index = 0
            elif key == "y":
                index = 1
            else:
                raise KeyError(f"У вектора есть только две компоненты x И y, получен ключ {key}")

        elif isinstance(key, int):
            index = key
        else:
            raise KeyError("Ключ должен быть целым числом или именем компоненты")

        if index < 0:
            index += size
        if not 0 <= index < size:
            raise IndexError("Индекс компоненты вне диапозона")

        return index


'''def main() -> None:
    
    v = Vector2D.from_points((1, 2), (4, 6))
    w = Vector2D(1, 2)

    print(repr(v))   # Vector2D(3, 4)
    print(v + w)     # Vector2D(4, 6)
    print(v * 2)     # Vector2D(6, 8)
    print(2 * v)     # Vector2D(6, 8)
    print(abs(v))    # 5.0
    print(v.dot(w))  # 11
    print(v @ w)     # 11

    print(v[-1])     # 4
    v[-1] = 7
    print(v.y)       # 7

    v["x"] = 2
    print(v["x"])    # 2


if __name__ == "__main__":
    main()'''
