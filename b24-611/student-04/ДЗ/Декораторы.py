def log_call(function):

    def wrapper(*args, **kwargs):

        print(f"{function.__name__}: args={args}, kwargs={kwargs}")

        result = function(*args, **kwargs)

        return result

    return wrapper


@log_call
def add(a, b):
    return a + b


print(add(2, b=3))
