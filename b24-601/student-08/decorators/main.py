from functools import wraps


def log_call(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"{function.__name__}: args={args}, kwargs={kwargs}")
        return function(*args, **kwargs)

    return wrapper


@log_call
def add(a, b):
    return a + b


if __name__ == "__main__":
    print(add(2, b=3))
