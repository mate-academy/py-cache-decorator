from typing import Callable, Any
from functools import wraps


def cache(func: Callable) -> Callable:
    cached: dict = {}

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (args, tuple(sorted(kwargs.items())))

        if key not in cached:
            print("Calculating new result")
            cached[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")

        return cached[key]

    return wrapper
