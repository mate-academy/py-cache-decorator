from functools import wraps
from typing import Callable, Any


def cache(func: Callable) -> Callable:
    sklad = {}

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in sklad:
            print("Calculating new result")
            sklad[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return sklad[key]
    return wrapper
