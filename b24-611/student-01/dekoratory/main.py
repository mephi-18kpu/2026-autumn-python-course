from decorators import log_call


@log_call
def add(a, b):
    return a + b


print(add(2, b=3))
