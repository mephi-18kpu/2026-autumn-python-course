import time
from collections.abc import Callable


def measure_execution_time(
    function: Callable[..., object], *args: object, **kwargs: object
) -> tuple[object, float]:
    start_time = time.perf_counter()
    result = function(*args, **kwargs)
    return result, time.perf_counter() - start_time


def make_report(title, *values, unit="В", **metadata):
    average = sum(values) / len(values) if values else "нет данных"
    lines = [title, f"Количество: {len(values)}", f"Среднее: {average}", f"Единица: {unit}"]
    for key, value in metadata.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)


print(make_report("Напряжение", 3.1, 3.3, source="датчик", room="лаборатория"))
values = [20, 22, 21]
options = {"unit": "°C", "room": "аудитория", "source": "термометр"}
print(make_report("Температура", *values, **options))
report, elapsed = measure_execution_time(make_report, "Контроль", source="резервный датчик")
print(report)
print(f"Время выполнения: {elapsed:.9f} с")
