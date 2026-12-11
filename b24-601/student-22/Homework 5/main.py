import time


def make_report(title, *values, unit="B", **metadata):
    count = len(values)

    if count > 0:
        average = sum(values) / count
        average_str = f"{average:.2f} {unit}"
    else:
        average_str = "нет данных"

    report = f"{title}\n"
    report += f"Количество измерений: {count}\n"
    report += f"Среднее значение: {average_str}\n"
    report += f"Единица измерения: {unit}\n"

    if metadata:
        report += "Метаданные:\n"
        for key, value in metadata.items():
            report += f"  {key}: {value}\n"

    return report


def measure_execution_time(func, *args, **kwargs):
    start_time = time.time()
    result = func(*args, **kwargs)
    end_time = time.time()

    execution_time = end_time - start_time

    print(result)
    print(f"Время выполнения: {execution_time:.6f} секунд\n")

    return result


print("Первый вызов (явные аргументы):")
report1 = make_report(
    "Тестирование памяти",
    100, 200, 150, 300, 250,
    unit="MB",
    source="датчик",
    room="лаборатория"
)
print(report1)

print("Второй вызов (распаковка):")
values_list = [50, 75, 100, 125]
metadata_dict = {
    "source": "сенсор",
    "room": "офис",
    "date": "2026-12-12"
}

report2 = make_report(
    "Измерение температуры",
    *values_list,
    unit="°C",
    **metadata_dict
)
print(report2)

print("Третий вызов (через measure_execution_time):")
measure_execution_time(
    make_report,
    "Быстрый тест",
    10, 20, 30,
    unit="KB",
    source="тест",
    location="дом"
)