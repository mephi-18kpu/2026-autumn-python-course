from typing import NamedTuple


class TriaxialData(NamedTuple):
    x_coord: float|int = 0.0
    y_coord: float | int = 0.0
    z_coord: float | int = 0.0

data = TriaxialData(x_coord=1,
                    y_coord=2,
                    z_coord=3)
class ImuData(NamedTuple):
    time: float|ibt
    acc: TriaxialData
    gyro: TriaxialData

    def __str__(self) -> str:
        return (f'Time: {self.time}\n'
                f'Acc: {self.acc}\n'
                f'Gypro: {self.gyro}')





