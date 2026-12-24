
import numpy as np
from numpy.typing import NDArray


from .type_aliases import Integrand

#############################################


def integrate_left_rectangles(
    nodes: NDArray[np.float64], function: Integrand
) -> float:
    """Суммирует площади прямоугольников по левым узлам."""
    if nodes.ndim != 1 or len(nodes) < 2:
        raise ValueError("Нужен одномерный массив из двух или более узлов.")

    h = nodes[1] - nodes[0]
    total = sum(function(float(x)) for x in nodes[:-1])
    return float(h * total)


def integrate_right_rectangles(
    nodes: NDArray[np.float64], function: Integrand
) -> float:
    """Суммирует площади прямоугольников по правым узлам."""
    if nodes.ndim != 1 or len(nodes) < 2:
        raise ValueError("Нужен одномерный массив из двух или более узлов.")

    h = nodes[1] - nodes[0]
    total = sum(function(float(x)) for x in nodes[1:])
    return float(h * total)


def integrate_midpoint_rectangles(
    nodes: NDArray[np.float64], function: Integrand
) -> float:
    """Вычисляет площади прямоугольников по серединам интервалов."""
    if nodes.ndim != 1 or len(nodes) < 2:
        raise ValueError("Нужен одномерный массив из двух или более узлов.")

    h = nodes[1] - nodes[0]
    midpoints = (nodes[:-1] + nodes[1:]) / 2
    total = sum(function(float(x)) for x in midpoints)
    return float(h * total)
