# System imports
from collections.abc import Callable
import time


def measure_execution_time(
    function: Callable[..., object],
    *args: object,
    **kwargs: object,
) -> tuple[object, float]:
    start_time = time.perf_counter()
    result = function(*args, **kwargs)
    stop_time = time.perf_counter()
    return result, stop_time - start_time


def make_report(title: str, *values: float, unit: str = "В", **metadata: str) -> str:
    lines = [title, f"Количество измерений: {len(values)}"]
    if values:
        average = sum(values) / len(values)
        lines.append(f"Среднее значение: {average}")
    else:
        lines.append("Среднее значение: нет данных")

    lines.append(f"Единица измерения: {unit}")
    for key, value in metadata.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(make_report("Напряжение", 4.9, 5.1, source="вольтметр", room="лаборатория"))
    values = [20, 21, 22]
    options = {"unit": "°C", "source": "термометр", "room": "аудитория 3"}
    report, elapsed = measure_execution_time(make_report, "Температура", *values, **options)
    print(report)
    print(f"Время выполнения: {elapsed:.9f} с")
    print(make_report("Контрольный замер"))
