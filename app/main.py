from typing import Callable
from functools import wraps


def cache(func: Callable) -> Callable:
    storage = {}

    @wraps(func)
    def inner(*args, **kwargs) -> None:
        key = (args, tuple(sorted(kwargs.items())))
        if key not in storage:
            print("Calculating new result")
            storage[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return storage[key]
    return inner
