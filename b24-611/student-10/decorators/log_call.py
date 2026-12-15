
"""Декоратор для логирования вызовов функции."""

# System imports

# External imports

# User imports

#############################################

def log_call(function):
    def wrapper(*args, **kwargs):
        print(f"{function.__name__}: args={args}, kwargs={kwargs}")
        return function(*args, **kwargs)

    return wrapper


@log_call
def add(a, b):
    return a + b


print(add(2, b=3))
