# System imports
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
# External imports

# User imports
from moving_average import moving_average

###############################################

input_path = Path(__file__).parent / "sensor_data.txt"

time_values = []
sensor_values = []

with input_path.open(mode="r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        stripped_line = line.strip()
        if not stripped_line or stripped_line.startswith("#"):
            continue

        fields = stripped_line.split()
        if len(fields) != 2:
            raise ValueError(f"В строке {line_number} должны быть два числа")

        time_value, sensor_value = map(float, fields)
        time_values.append(time_value)
        sensor_values.append(sensor_value)

print("Шаг времени: ", time_values[1] - time_values[0])
print("Количество измерений в секунду: ", time_values.index(1.0) - 1)

time = np.array(time_values)
sensor = np.array(sensor_values)

time_5 = moving_average(time, window=5)
sensor_5 = moving_average(sensor, window=5)

time_21 = moving_average(time, window=21)
sensor_21 = moving_average(sensor, window=21)

time_51 = moving_average(time, window=51)
sensor_51 = moving_average(sensor, window=51)

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(time_5, sensor_5, label="sensor", color="tab:blue")
ax.plot(time_21, sensor_21, label="sensor", color="tab:orange")
ax.plot(time_51, sensor_51, label="sensor", color="tab:red")
ax.grid(True)
ax.legend()
plt.show()
