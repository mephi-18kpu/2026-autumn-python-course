"""Программа для анализа введённых оценок."""

# System imports

# External imports
from pathlib import Path

# User imports
# from other_file import calculate_average, get_good_scores

#############################################


"""
Тренировка по модулям.

print("Значение __name__ в other_file.py:", __name__)
print("Значение __file__ в other_file.py:", __file__)

entered_scores = input("Введите оценки через пробел: ")
scores = [int(value) for value in entered_scores.split()]

if scores:
    good_scores = get_good_scores(scores)

    print("Средняя оценка: ", calculate_average(scores))
    print("Оценок не ниже четырех: ", len(good_scores))
    print("Сами оценки: ", good_scores)
else:
    print("Оценки не введены")
"""


"""
Пример 1.

script_directory = Path(__file__).resolve().parent
data_path = script_directory / "data" / "measurements.txt"
print(data_path)
"""


"""
Пример 2.

path = Path("data") / ".." / "data" / "measurements.txt"
print(path)
print(path.resolve())
"""

"""
Пример 3.

script_directory = Path(__file__).resolve().parent
data_directory = script_directory / "data"
data_directory.mkdir(exist_ok=True)

data_path = data_directory / "measurements.txt"
if data_path.is_file():
    text = data_path.read_text(encoding="utf-8")
    print(text, end="")

    copy_path = data_directory / "measurements_copy.txt"
    copy_path.write_text(text, encoding="utf-8")
    print(copy_path.name)
"""


"""
Пример 4.

data_directory = Path(__file__).resolve().parent / "data" / "series"
example_path = data_directory / "sensor_a.txt"

print(example_path.name)  # sensor_a.txt.
print(example_path.stem)  # sensor_a.
print(example_path.suffix)  # .txt.
print(example_path.is_file())  # True, если файл находится на месте.

for path in data_directory.iterdir():
    print(path.name)  # Имена файлов каталога; порядок не гарантирован.
"""

"""
Самостоятельное задание.
"""

# Переменные необходимые для хранения данных.
data_on_series = {}
data_on_angles = {}
max_length = ""
max_length_series = ""
max_length_angles = ""
amount = 0
text_res = []

# Сохраняем пути к интересующим нас папкам.
data_directory = Path(__file__).resolve().parent
series_directory = Path(__file__).resolve().parent / "data" / "series"
angles_directory = Path(__file__).resolve().parent / "data" / "angles"

# Обход txt элементов каталога для series.
for path in series_directory.iterdir():
    if path.suffix == ".txt" and path.is_file():
        text = path.read_text(encoding="utf-8")
        data = text.split("\n")

        num = 0
        strang = []
        for index in range(len(data)):
            if data[index].strip() != "":
                num += 1
                strang.append(data[index])

        # Сохраняет в словарь кортеж состоящий из первого элемента, последнего элемента, количества строк.
        data_on_series[path] = (strang[0], strang[-1], num)

# Обход txt элементов каталога для series.
for path in angles_directory.iterdir():
    if path.suffix == ".txt" and path.is_file():
        text = path.read_text(encoding="utf-8")
        data = text.split("\n")

        num = 0
        strang = []
        for index in range(len(data)):
            if data[index].strip() != "":
                num += 1
                strang.append(data[index])

        # Сохраняет в словарь кортеж состоящий из первого элемента, последнего элемента, количества строк.
        data_on_angles[path] = (strang[0], strang[-1], num)

general_data = data_on_angles | data_on_series

# Нахождение файлов состоящих из большего количества строк.
flag = 1
for key in general_data:
    if flag == 1:
        max_length = key
        flag -= 1
    elif general_data[key][2] > general_data[max_length][2]:
        max_length = key

flag = 1
for key in data_on_series:
    if flag == 1:
        max_length_series = key
        flag -= 1
    elif data_on_series[key][2] > data_on_series[max_length_series][2]:
        max_length_series = key

flag = 1
for key in data_on_angles:
    if flag == 1:
        max_length_angles = key
        flag -= 1
    elif data_on_angles[key][2] > data_on_angles[max_length_angles][2]:
        max_length_angles = key

# Сумма всех непустых строк.
for key in general_data:
    amount += general_data[key][2]

# Создаем текст для наполнения ответа.
for key in general_data:
    text_res.append(str(general_data[key]))

# Создаем каталог.
copy_path = data_directory / "results"
copy_path.mkdir(exist_ok=True)

# Создаем файл для отчета.
res_path = data_directory / "results" / "files_report.txt"
res_path.write_text("\n".join(text_res), encoding="utf-8")

# Создаем файл для наибольшей серии.
copy_path = data_directory / "results" / "largest_file.txt"
copy_path.write_text(max_length.read_text(encoding="utf-8"), encoding="utf-8")
