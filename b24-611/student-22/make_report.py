"""Самостоятельное задание: отчёт по измерениям."""

# System imports
from collections.abc import Callable
import time

# External imports

# User imports

#############################################


def make_report(title: str, *values: float, unit: str = "В", **metadata: str) -> str:
    """Составить текстовый отчёт по измерениям.

    Args:
        title: Заголовок отчёта.
        *values: Числовые измерения, их может быть любое количество.
        unit: Единица измерения. Параметр после *values можно передать
            только по имени.
        **metadata: Дополнительные текстовые сведения, например source="датчик".

    Returns:
        Многострочный отчёт: заголовок, количество значений, среднее значение,
        единица измерения и сведения в порядке передачи.
    """
    lines = [title, f"Количество значений: {len(values)}"]

    if values:
        average = sum(values) / len(values)
        lines.append(f"Среднее значение: {average:.3f} {unit}")
    else:
        # Среднее пустого набора не определено: деление на len(values) == 0
        # дало бы ZeroDivisionError, поэтому случай обрабатывается отдельно.
        lines.append("Среднее значение: нет данных")

    lines.append(f"Единица измерения: {unit}")

    # kwargs сохраняет порядок передачи именованных аргументов.
    for name, value in metadata.items():
        lines.append(f"{name}: {value}")

    return "\n".join(lines)


def measure_execution_time(
    function: Callable[..., object],
    *args: object,
    **kwargs: object,
) -> tuple[object, float]:
    """Вызвать функцию и измерить время её выполнения.

    Args:
        function: Вызываемая функция.
        *args: Её позиционные аргументы.
        **kwargs: Её именованные аргументы.

    Returns:
        Результат функции и прошедшее время в секундах.
    """
    start_time = time.time()
    result = function(*args, **kwargs)
    stop_time = time.time()

    return result, stop_time - start_time


# Вызов 1: все аргументы записаны явно.
print(make_report(
    "Напряжение на входе",
    4.9,
    5.1,
    5.0,
    unit="В",
    source="датчик",
    room="лаборатория",
))

print()

# Вызов 2: заранее подготовленные список и словарь.
# *temperatures превращает список в отдельные позиционные аргументы,
# **metadata превращает пары словаря в именованные аргументы.
temperatures = [21.5, 22.0, 21.8, 22.4]
metadata = {"source": "термопара", "room": "склад"}
print(make_report("Температура", *temperatures, unit="°C", **metadata))

print()

# Набор без значений: среднее не вычисляется.
print(make_report("Пустая серия", source="архив"))

print()

# Передача make_report в measure_execution_time: аргументы попадают в args и
# kwargs и пересылаются без изменений через function(*args, **kwargs).
report, elapsed = measure_execution_time(
    make_report,
    "Температура",
    *temperatures,
    unit="°C",
    **metadata,
)
print(report)
print(f"Время выполнения: {elapsed:.6f} с")
