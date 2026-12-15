from _collections_abc import Callable
import time

def measure_execution_time(
    function: Callable[..., object],
    *args : object,
    **kwargs: object,
)-> tuple[object, float]:

    start_time = time.time()
    result = function(*args, **kwargs)
    stop_time = time.time()

    return result, stop_time - start_time

def make_report(
    title: str,
    *values: float,
    unit: str = "B",
    **metadata: str,
)-> str:

    count = len(values)
    average_text = f"{sum(values)/count:.2f} {unit}" if count > 0 else "нет данных"

    lines = [
        f"отчет:{title}",
        f"кол-во значений:{count}",
        f"среднее значение:{average_text}",
        f"единица измерения:{unit}",
    ]

    for key, val in metadata.items():
        lines.append(f"{key}:{val}")
    return "\n".join(lines)


#1 вызов с явно записанным именованными аргументами
report_direct = make_report(
    "калибровка канала",
    5.1,
    5.2,
    5.0,
    unit="мВ",
    source="датчик",
    room="лаборатория",
)

print(report_direct)
print("-" * 30)

#вызов с распаковкой заранее готового списка и словаря через * и **
measurments = [12.0, 12.4, 11.9, 12.1]
meta_info = {
    "source": "мультиметр",
    "room": "стенд 2",
    "operator": "иванов",
}

report_unpacked = make_report(
    "проверка питания",
    *measurments,
    unit="B",
    **meta_info,
)
print(report_unpacked)
print("-"*30)

#передача ф-ии в measure_execution_time()
report_timed, elapsed = measure_execution_time(
    make_report,
    "текст без данных",
    unit="A",
    source="симулятор",
)
print(report_timed)
print(f"время выполнения: {elapsed:.6f} сек")
