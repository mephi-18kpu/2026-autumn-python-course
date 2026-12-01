#System imports

#External imports
from abc import ABC, abstractmethod, abstractclassmethod
import numpy as np
import matplotlib.pyplot as plt

#User imports
from based_trajectory import Trajectory, TrajectoryFactory
from vector_2d import Vector2d

########################

class HyperbolicTrajectory(Trajectory):

    def __init__(self, a: float|int, b: float|int, *args, branch: float|int, **kwargs):
        if not (branch==1) or not (branch==-1):
            raise ValueError ('Параметр branch должен принимать значения +-1 ')
        if a <= 0:
            raise ValueError('Коэффициент при переменной должен быть положительным. Если вы хотите сделать его отрицательным измените значение branch ')
        self._a = a
        self._b = b
        self._branch=branch

    def __call__(self, t: float|int):
        return Vector2d(t, self._branch * self._a / t + self._b)

class HyperbolicTrajectoryFactory(TrajectoryFactory):

    @classmethod
    def from_console(cls)-> Trajectory:
        a=float(input('Коэффициент при квадратичном члене '))
        b=float(input('Свободный член '))
        branch = int(input('Значение параметра branch '))
        return HyperbolicTrajectory(a, b, branch)
