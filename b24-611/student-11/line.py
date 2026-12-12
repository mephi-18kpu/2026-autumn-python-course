from base_trajectory import Trajectory, TrajectoryFactory
from Vector2D import Vector2D
class LinearTrajectory(Trajectory):
    def __init__(self, start: Vector2D, direction: Vector2D):
        if not isinstance(start, Vector2D) or not isinstance(direction, Vector2D):
            raise TypeError("Not Vector2D")

        self._start = start
        self._direction = direction

    def __call__(self, t: float|int):
        return self._start+t*self._direction

class LinearTrajectoryFactory(TrajectoryFactory):
    @classmethod
    def from_console(cls) -> Trajectory:
        start_x = float(input("Введите начальную координату x:"))
        start_y = float(input("Введите начальную координату y:"))

        direction_x = float(input("Введите перемещение координаты x:"))
        direction_y = float(input("Введите перемещение координаты y:"))
    return LinearTrajectory

