from typing import Callable


def cache(func: Callable) -> Callable:
    add = {}

    def wrapper(*args, **kwargs) -> Callable:
        key = (args, tuple(kwargs.items()))
        if key not in add :
            print("Calculating new result")
            add[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return add[key]
    return wrapper
