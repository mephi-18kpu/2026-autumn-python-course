from time import perf_counter


def make_report(title, *values, unit="В", **metadata):
    mean = sum(values) / len(values) if values else "нет данных"
    report = f"{title}\nЧисло измерений: {len(values)}\n"
    report += f"Среднее: {mean}\nЕдиница измерения: {unit}"
    for name, text in metadata.items():
        report += f"\n{name}: {text}"
    return report


def measure_execution_time(function, *args, **kwargs):
    begin = perf_counter()
    result = function(*args, **kwargs)
    seconds = perf_counter() - begin
    return result, seconds


if __name__ == "__main__":
    print(make_report("Напряжение", 12, 11, 13, source="датчик", room="лаборатория"))

    readings = [3, 4, 5]
    details = {"unit": "А", "source": "амперметр", "room": "кабинет 12"}
    print(make_report("Сила тока", *readings, **details))

    text, duration = measure_execution_time(make_report, "Контрольный замер")
    print(text)
    print(f"Отчёт готов за {duration:.8f} с")
