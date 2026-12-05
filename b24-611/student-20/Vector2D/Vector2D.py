from abc import abstractmethod
import math



class Vector2D:
    DIMENSION = 2

    def __init__(self, x: float, y:float):
        self._x=x
        self._y=y

    @classmethod
    def from_point(cls,
                   start: tuple[float, float],
                   end: tuple[float, float]) -> "Vector2D":
        start_x, start_y = start
        end_x, end_y = end
        return cls(end_x - start_x, end_y - start_y)

    @property
    def x(self) -> float|int:
        return self._x

    @property
    def y(self) -> float|int:
        return self._y

    def __str__(self) -> str:
        return f"Vector({self._x, self._y})"

    def __repr__(self) -> str:
        return f"Vector (id= {id(self)}): .x={self.x}, .y={self.y}"

    def  __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            raise TypeError("Сложение поддерживается тоько с дургими Vector2D")
        return Vector2D(self._x+other._x, self._y+other._y)

    def __mul__(self, scalar: float) -> "Vector2D":
        if not isinstance(scalar(int, float)):
            raise TypeError("Сложение поддерживается тоько со скаляром")
        return Vector2D(self._x*scalar, self._y*scalar)

    def __rmul__(self, scalar: float) -> "Vector2D":
        return self.__mul__(scalar)

    def  __matmul__(self, other: "Vector2D") -> float:
        if not isinstance(other, Vector2D):
            raise TypeError("Сложение поддерживается тоько с дургими Vector2D")
        return self._x*other._x+self._y*other._y

    def dot(self, other: "Vector2D") -> float:
        return self.__matmul__(other)

    def __abs__(self) ->"Vector2D":
        return math.sqrt(self._x**2 + self._y**2)

    def __getitem__(self, key):
        if isinstance(key, str):
            if key=="x":
                return self._x
            elif key =="y":
                return self._y
            raise KeyError(f"Попытка получить несуществующее значение по ключу ({key})")
        if isinstance(key, int):
            index=self._normalise_index(key, Vector2D.DIMENSION)
            if index==0:
                return self._x
            if index==1:
                return self._y
            raise TypeError(f"Неподдерживаемая строка {type(key)}")

    def __setitem__(self, key, value):
        if isinstance(key, str):
            if key=="x":
                self._x=value
                return
            elif key =="y":
                self._y=value
                return
            raise KeyError(f"Попытка получить несуществующее значение по ключу ({key})")
        if isinstance(key, int):
            index=self._normalise_index(key, Vector2D.DIMENSION)
            if index==0:
                self._x=value
                return
            if index==1:
                self._y=value
                return
            raise TypeError(f"Неподдерживаемая строка {type(key)}")

    @staticmethod
    def _normalise_index(index: int, size: int) -> int:
        if index < 0:
            index+=size
        if 0<=index<size:
            return index
        raise IndexError("Выход за предел границ")


if __name__ == "__main__":
    Vector_1 = Vector2D(2,5)
    Vector_2 = Vector2D.from_point((1,2), (3,5))

    displacement=Vector2D(-1,-2)

    print(Vector_1+Vector_2)
    print(Vector_1 @ Vector_2)

    print(Vector_1+ 2* displacement)

    displacement["x"]=0
    displacement[-1]=2

    print(Vector_2+displacement)
