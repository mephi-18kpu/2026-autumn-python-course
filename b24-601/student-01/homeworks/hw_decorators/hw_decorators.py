def log_call(function):
    def wrapper(*args, **kwargs):
        print(f"{function.__name__}: args={args}, kwargs={kwargs}")
        return function(*args, **kwargs)

    return wrapper


@log_call
def add(a, b):
    return a + b


@log_call
def greet(name, *tags, greeting="Привет", **extra):
    return f"{greeting}, {name}!"


print(add(2, b=3))
print(greet("Дорогой снежок", "студент", greeting="Ва цао ни ма", group="Б24-601"))
