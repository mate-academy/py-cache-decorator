from functools import wraps
from typing import Callable


def cache(func: Callable) -> Callable:
    cached = {}

    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cached:
            cached[key] = func(*args, **kwargs)
        return cached[key]

    return wrapper
