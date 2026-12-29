from functools import wraps
from typing import Callable, Any


def cache(func: Callable) -> Callable:
    storage = {}

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in storage:
            print("Calculating new result")
            storage[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return storage[key]
    return wrapper
