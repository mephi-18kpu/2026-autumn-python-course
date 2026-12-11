from collections.abc import Callable
import time


def measure_execution_time(
    function: Callable[..., object],
    *args: object,
    **kwargs: object,
) -> tuple[object, float]:
    
    start_time = time.time()
    result = function(*args, **kwargs)
    stop_time = time.time()

    return result, stop_time - start_time


def make_report(
    title: str,
    *values: float,
    unit: str = "В",
    **metadata: str,
) -> str:
    
    count = len(values)
    average_text = f"{sum(values) / count:.2f}" if count > 0 else "нет данных"

    lines = [
        f"Отчёт: {title}",
        f"Количество значений: {count}",
        f"Среднее значение: {average_text}",
        f"Единица измерения: {unit}",
    ]

    for key, value in metadata.items():
        lines.append(f"{key}: {value}")

    return "\n".join(lines)


report_1 = make_report(
    "Замер напряжения",
    3.28,
    3.31,
    3.30,
    unit="В",
    source="датчик",
    room="лаборатория",
)
print(report_1)
print("-" * 35)

measurements = [21.5, 22.0, 21.8, 22.3]
extra_info = {
    "source": "термопары",
    "room": "цех №2",
    "operator": "Иванов",
}

report_2, elapsed = measure_execution_time(
    make_report,
    "Контроль температуры",
    *measurements,
    unit="°C",
    **extra_info,
)

print(report_2)
print(f"\nВремя выполнения: {elapsed:.6f} сек.")
