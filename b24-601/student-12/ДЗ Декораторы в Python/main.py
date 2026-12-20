def log_call(function):
    def wrapper(*args, **kwargs):
        # В примере с add число 2 попадёт в args, а b=3 — в kwargs.
        print(f"{function.__name__}: args={args}, kwargs={kwargs}")
        # Возвращаю результат, чтобы print снаружи вывел 5.
        return function(*args, **kwargs)

    return wrapper


@log_call
def add(a, b):
    return a + b


if __name__ == "__main__":
    print(add(2, b=3))
