import time
def make_report(title, *values, unit="В", **metadata):
    count = len(values)
    if count == 0:
        avg_str = "нет данных"
    else:
        avg = sum(values) / count
        avg_str = f"{avg:.2f}"

    lines = [
        f"Отчёт: {title}",
        f"Количество измерений: {count}",
        f"Среднее значение: {avg_str} ({unit})" if count > 0 else f"Среднее значение: {avg_str}",
    ]

    for key, value in metadata.items():
        lines.append(f"{key}: {value}")

    return "\n".join(lines)


def measure_execution_time(func, *args, **kwargs):
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    return result, elapsed


report1 = make_report(
    "Температура в цехе",
    22.5, 23.1, 21.8,
    unit="°C",
    source="датчик",
    room="лаборатория"
)


prepared_values = [10.1, 10.3, 9.9, 10.2]
prepared_metadata = {
    "source": "мультиметр",
    "room": "склад",
    "operator": "Иван"
}

report2 = make_report(
    "Напряжение сети",
    *prepared_values,
    unit="В",
    **prepared_metadata
)


res1, time1 = measure_execution_time(
    make_report, "Температура в цехе", 22.5, 23.1, 21.8,
    unit="°C", source="датчик", room="лаборатория"
)
print(res1)




print(f"Время выполнения: {time1:.6f} сек.\n")

res2, time2 = measure_execution_time(
    make_report, "Напряжение сети", *prepared_values,
    unit="В", **prepared_metadata
)
print(res2)
print(f"Время выполнения: {time2:.6f} сек.")
