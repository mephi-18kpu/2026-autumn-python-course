import time


def measure_execution_time(function, *args, **kwargs):
    start = time.perf_counter()
    result = function(*args, **kwargs)
    return result, time.perf_counter() - start


def make_report(title, *values, unit="В", **metadata):
    # Проверяю, есть ли измерения, чтобы не делить на ноль.
    if values:
        average = sum(values) / len(values)
    else:
        average = "нет данных"

    lines = [
        title,
        f"Количество значений: {len(values)}",
        f"Среднее значение: {average}",
        f"Единица измерения: {unit}",
    ]
    for key, value in metadata.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(make_report("Напряжение", 5, 6, 4, source="вольтметр", room="кабинет 2"))
    print()

    values = [20, 22, 21]
    info = {"unit": "°C", "source": "датчик", "room": "лаборатория"}
    # Через * передаю измерения по одному, а через ** — параметры по именам.
    report, elapsed = measure_execution_time(make_report, "Температура", *values, **info)
    print(report)
    print(f"Время выполнения: {elapsed:.8f} с")
