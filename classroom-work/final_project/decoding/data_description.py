from typing import NamedTuple


class TriaxialData(NamedTuple):
    x_coord: float|int = 0.0
    y_coord: float|int = 0.0
    z_coord: float|int = 0.0


class ImuData(NamedTuple):
    time: float|int
    acc:  TriaxialData
    gyro: TriaxialData

    def __str__(self) -> str:
        return (f'Time: {self.time}\n'
                f'Acc:  {self.acc}\n'
                f'Gyro: {self.gyro}')


class ImuDataIndexes:
    time_index = 4   #время идет с 4 байта
    acc_index  = 8   #ускорение идет с 8 байта
    gyro_index = 20  #угловое ускорение 3 раза по флоту который 4 байта
