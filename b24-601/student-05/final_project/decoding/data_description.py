from typing import NamedTuple


class TriaxialData(NamedTuple):
    x_coord: float|int = 0.0
    y_coord: float|int = 0.0
    z_coord: float|int = 0.0


class ImuData(NamedTuple):
    time: float|int
    acc: TriaxialData
    gyro: TriaxialData

    def __str__(self) -> str:
        return (f'Time: {self.time}\n'
                f'Acc: {self.acc}\n'
                f'Gyro: {self.gyro}')

data = ImuData(time=1.5, acc = TriaxialData(1,2,3), gyro = TriaxialData(10,20,30))
print(data)
