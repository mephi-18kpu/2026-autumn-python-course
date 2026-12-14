from collections.abc import Callable
from functools import wraps
from typing import Any
import time


def log_call(function: Callable[..., Any]) -> Callable[..., Any]:

    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"{function.__name__}: args={args}, kwargs={kwargs}")
        return function(*args, **kwargs)

    return wrapper


@log_call
def add(a: int | float, b: int | float) -> int | float:
    return a + b


print(add(2, b=3))



def timer(function):
    def wrapper():
        start_time = time.time()
        result = function()
        elapsed = time.time() - start_time
        print(f"Время выполнения: {elapsed:.3f} с")
        return result

    return wrapper


@timer
def get_number():
    time.sleep(1.5)
    return 124


print(get_number())

