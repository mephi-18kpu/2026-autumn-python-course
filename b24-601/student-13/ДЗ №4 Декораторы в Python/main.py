from functools import wraps


def log_call(function):
    @wraps(function)
    def logged(*args, **kwargs):
        name = function.__name__
        print(f"{name}: args={args}, kwargs={kwargs}")
        result = function(*args, **kwargs)
        return result

    return logged


@log_call
def add(a, b):
    return a + b


if __name__ == "__main__":
    total = add(2, b=3)
    print(total)
