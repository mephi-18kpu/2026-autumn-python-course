# System imports
from pathlib import Path

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports

#############################################

"""
Самостоятельное задание 2.
"""

# Объявляем необходимые переменные.
data = {}
res_text = ""
max_index: Path | None = None

# Определяем рабочую папку и задаем путь к данным.
root_path = Path(__file__).resolve().parent
data_path = root_path / "data" / "angles"

# Читаем файлы с данными и заполняем словарь.
for path in sorted(data_path.iterdir()):
    if path.suffix == ".txt" and path.is_file():
        data_text = np.loadtxt(path)

        max_deg = max(data_text)

        num = []
        for index in range(len(data_text)):
            if np.sin(np.radians(data_text)[index]) > 0.6:
                num.append(np.sin(np.radians(data_text)[index]))

        data[path] = {
            "name":    path.stem,                           # Название серии.
            "rad":     np.deg2rad(data_text),               # Серия в радианах
            "deg":     data_text,                           # Серия в градусах
            "cos":     np.cos(np.deg2rad(data_text)),       # Рассчитанные значения косинусов
            "sin":     np.sin(np.deg2rad(data_text)),       # Рассчитанные значения синусов
            "max_deg": max_deg,                             # Максимальный угол
            "max_num": len(num)                             # Список значений синуса больше 0.6.
        }

# Ищем файл с наибольшим количеством значений синусам больше 0.6
for key in data:
    if max_index is None:
        max_index = key
    elif data[key]["max_num"] > data[max_index]['max_num']:
        max_index = key

# Сохраняем данные.
res_path = root_path / "results" / "angles"
res_path.mkdir(exist_ok=True, parents=True)

for key in data:
    file_res_path = res_path / f"{data[key]['name']}_sin.txt"
    np.savetxt(file_res_path, data[key]['sin'], fmt="%.4f")

for key in data:
    file_res_path = res_path / f"{data[key]['name']}_cos.txt"
    np.savetxt(file_res_path, data[key]['cos'], fmt="%.4f")

for key in data:
    if key != max_index:
        res_text += f"Название файла: {data[key]['name']}\n" \
                    f"Максимальный угол: {data[key]['max_deg']}\n" \
                    f"Количество синусов больше 0.6: {data[key]['max_num']}\n" \
                    f"\n"
    else:
        res_text += f"Название файла: {data[key]['name']}\n" \
                    f"Максимальный угол: {data[key]['max_deg']}\n" \
                    f"Количество синусов больше 0.6: {data[key]['max_num']} Максимальное значение.\n" \
                    f"\n"

file_res_path = root_path / "results" / "angles_report.txt"
file_res_path.write_text(res_text, encoding="utf-8")

# Строим графики.
for key in data:
    fig, ax = plt.subplots()

    x_grid = np.linspace(0, 180, 181)
    ax.plot(x_grid, np.sin(np.radians(x_grid)), ls=":", color="green")
    ax.plot(x_grid, np.cos(np.radians(x_grid)), ls="-.", color="green")

    ax.scatter(data[key]["deg"], data[key]["cos"], label="cos", marker="s", s=10)
    ax.scatter(data[key]["deg"], data[key]["sin"], label="sin", marker="s", s=10)

    ax.set_xlabel("Градусы")
    ax.set_ylabel("Значение функции")
    ax.set_title(f"Отображение набора {data[key]['name']}.")
    ax.grid(True)
    ax.set_xlim(0, 180)
    ax.legend()

    plt.savefig(res_path / f"{data[key]['name']}.png", dpi=600)
