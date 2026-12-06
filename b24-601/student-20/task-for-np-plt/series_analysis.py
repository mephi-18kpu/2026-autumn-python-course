# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports

#############################################

"""
Самостоятельное задание 1.
"""

# Объявляем необходимые переменные.
# В словаре в качестве ключа будем хранить путь к файлу с данными.
# В кортеже первыми аргументом будет название, вторым количество значений, третьим минимум, четвертым максимум,
# пятым среднее, шестым стандартное отклонение.
data = {}
max_mean: Path | None = None
min_standard_deviation: Path | None = None
text_res = ''

# Определяем рабочую папку и задаем путь к данным.
root_path = Path(__file__).resolve().parent
data_path = root_path / "data" / "series"

# Читаем файлы с данными и заполняем словарь.
for path in sorted(data_path.iterdir()):
    if path.suffix == ".txt" and path.is_file():
        data_text = np.loadtxt(path)

        average_value = np.mean(data_text)

        number_values_above_the_average = 0
        for value in data_text:
            if value > average_value:
                number_values_above_the_average += 1

        data[path] = (path.stem,                            # Имя файла
                      len(data_text),                       # Количество значений
                      min(data_text),                       # Минимум
                      max(data_text),                       # Максимум
                      np.mean(data_text),                   # Среднее
                      number_values_above_the_average,      # Количество значений выше среднего
                      np.std(data_text)                     # Стандартное отклонение.
                      )

# Ищем наибольшее среднее.
for key in data:
    if max_mean is None:
        max_mean = key
    elif data[key][4] > data[max_mean][4]:
        max_mean = key

# Ищем наименьшее стандартное отклонение.
for key in data:
    if min_standard_deviation is None:
        min_standard_deviation = key
    elif data[key][-1] < data[min_standard_deviation][-1]:
        min_standard_deviation = key

# Создаем каталог.
copy_path = root_path / "results"
copy_path.mkdir(exist_ok=True)

# Пишем текст.
for key in data:
    if key == max_mean and key == min_standard_deviation:
        text_res += f"Для файла {data[key][0]}\n" \
                    f"Количество значений: {data[key][1]}\n" \
                    f"Минимум: {data[key][2]:.3f}\n" \
                    f"Максимум: {data[key][3]:.3f}\n" \
                    f"Среднее: {data[key][4]:.3f} Оно наибольшее.\n" \
                    f"Количество значений больше среднего: {data[key][5]}\n" \
                    f"Стандартное отклонение: {data[key][6]:.3f} Оно наименьшее.\n"
    elif key == max_mean:
        text_res += f"Для файла {data[key][0]}\n" \
                    f"Количество значений: {data[key][1]}\n" \
                    f"Минимум: {data[key][2]:.3f}\n" \
                    f"Максимум: {data[key][3]:.3f}\n" \
                    f"Среднее: {data[key][4]:.3f} Оно наибольшее.\n" \
                    f"Количество значений больше среднего: {data[key][5]}\n" \
                    f"Стандартное отклонение: {data[key][6]:.3f}\n"
    elif key == min_standard_deviation:
        text_res += f"Для файла {data[key][0]}\n" \
                    f"Количество значений: {data[key][1]}\n" \
                    f"Минимум: {data[key][2]:.3f}\n" \
                    f"Максимум: {data[key][3]:.3f}\n" \
                    f"Среднее: {data[key][4]:.3f}\n" \
                    f"Количество значений больше среднего: {data[key][5]}\n" \
                    f"Стандартное отклонение: {data[key][6]:.3f} Оно наименьшее.\n"
    else:
        text_res += f"Для файла {data[key][0]}\n" \
                    f"Количество значений: {data[key][1]}\n" \
                    f"Минимум: {data[key][2]:.3f}\n" \
                    f"Максимум: {data[key][3]:.3f}\n" \
                    f"Среднее: {data[key][4]:.3f}\n" \
                    f"Количество значений больше среднего: {data[key][5]}\n" \
                    f"Стандартное отклонение: {data[key][6]:.3f}\n"

# Создаем файл для отчета.
res_path = copy_path / "series_report.txt"
res_path.write_text(text_res, encoding="utf-8")

# Создаем график.
fig, ax = plt.subplots()

# Отображаем серии с помощью графика.
for key in data:
    ax.plot(np.arange(0, data[key][1], 1), np.loadtxt(key), label=data[key][0])

# Внешнее оформление.
ax.set_xlabel("Индекс элемента")
ax.set_ylabel("Значение элемента")
ax.set_title("Отображение экспериментальных серий.")
ax.grid(True)
ax.legend()
plt.savefig(copy_path / "series.png", dpi=600)
