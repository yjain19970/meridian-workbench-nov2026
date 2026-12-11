import functools


def shout(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        """wrapper doc"""
        return function(*args, **kwargs).upper()
    return wrapper

@shout
def greet(name):
    """Say hello."""
    return "hello " + name

@shout
def printHello(name: str):
    """ here is the documentation....."""
    #print(name)
    return name


print(greet("yash"), greet.__name__, greet.__doc__)
print(printHello("yo!"))