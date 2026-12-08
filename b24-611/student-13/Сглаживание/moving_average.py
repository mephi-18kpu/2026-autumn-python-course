# System imports
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# External imports

# User imports
###############################################

def moving_average(data: NDArray[np.float64], window: int) -> NDArray[np.float64]:
    clear_values = []

    for i in range(len(data) - window + 1):
        clear_values.append(np.mean(data[i:i + window]))

    return np.array(clear_values)


if __name__ == '__main__':
    values = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    print(moving_average(values, window=5))
