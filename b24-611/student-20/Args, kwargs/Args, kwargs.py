from collections.abc import Callable
import time
from numpy.ma.extras import average


def make_report(title: str, *values, unit="B", **metadata: str):
    """Вывести отчет по измерениям

    Args:
        title: заголовок
        *values: значения измерений
        **metadata: дополнительные сведения
    """
    count=len(*values)
    if count==0:
        st="Нет данных"
        print(f"{title}\n {st}")
    else:
        st="Всего измерений:"
        aver=average(*values)
        print(f"{title}\n {st}{count}\n", f"Среднее по измерениям:{aver}{unit}")
    print(f"Единицы измерения: {unit}")
    for key, value in metadata.items():
        print(f"{key}: {value}")


val=[1, 2, 3, 4, 5, 6, 7]
#make_report("Отчет по измерениям", val, unit="B", source="датчик", room="лаборатория")


def measure_execution_time(function: Callable[..., object],
                           *args: object,
                           **kwargs: object,
                           ) -> tuple[float, object]:
    """Вызвать функцию и измерить время её выполнения.

        Args:
            function: Вызываемая функция
            *args: Её позиционные аргументы
            **kwargs: Её именованные аргументы

        Returns:
            Результат функции и прошедшее время в секундах
        """
    start_time = time.time()
    result = function(*args, **kwargs)
    stop_time = time.time()

    return result, stop_time - start_time

function=make_report
result, elapsed=measure_execution_time(function, "Отчет по измерениям", val,
                                       unit="B", source="датчик", room="лаборатория")
print(result)
print(elapsed)
