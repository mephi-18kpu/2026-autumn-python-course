def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"{func.__name__}: args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        return result
    return wrapper


@log_call
def add(a, b):
    return a + b


if __name__ == "__main__":
    print(add(2, b=3))
