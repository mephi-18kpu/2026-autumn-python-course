#System imports

#External imports
from abc import ABC, abstractmethod, abstractclassmethod
import numpy as np
import matplotlib.pyplot as plt

#User imports
from based_trajectory import Trajectory, TrajectoryFactory
from vector_2d import Vector2d

########################

class ParabolicTrajectory(Trajectory):

    def __init__(self, a: float|int, b: float|int, c:float|int):
        if a == 0:
            raise ValueError('Коэффициент при квадратичном члене не должен быть нулевым')
        self._a = a
        self._b = b
        self._c = c

    def __call__(self, t: float|int):
        return(self._a * t * t + self._b * t + self._c)

class ParabolicTrajectoryFactory(TrajectoryFactory):

    @classmethod
    def from_console(cls)-> Trajectory:
        a=float(input('Коэффициент при квадратичном члене '))
        b=float(input('Коэффициент при линейном члене '))
        c=float(input('Свободный член '))
        return ParabolicTrajectory(a, b, c)

if __name__ == '__main__':
    parabola=ParabolicTrajectoryFactory.from_console()
    check=float(input('Введите проверочное значение '))
    print(f'Значение параболы при данном параметре {parabola(check)}')

    start_point = float(input('Graph start point '))
    end_point = float(input('Graph end point '))
    num = int(input('number of points '))
    if not isinstance(num, int):
        raise ValueError('Число точек должно быть целым ')
    x_vals = np.linspace(start_point, end_point, num)
    y_vals = parabola(x_vals)

    fig, ax = plt.subplots(1, 1, figsize=(8, 4))
    ax.plot(x_vals, y_vals, color='tab:blue')
    plt.show()
