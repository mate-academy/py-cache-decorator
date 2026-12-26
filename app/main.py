import functools
from typing import Callable


def cache(func: Callable) -> Callable:
    cached = {}

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cached:
            cached[key] = func(*args, **kwargs)
            print("First call")
        else:
            print("Using cache")
        return cached[key]

    return wrapper
