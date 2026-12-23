def log_call(function):
    def wrapper(*args, **kwargs):
        print(f"{function.__name__}: args={args}, kwargs={kwargs}")
        result = function(*args, **kwargs)
        return result

    return wrapper
