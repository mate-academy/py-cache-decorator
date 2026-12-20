from typing import Any, Callable
from functools import wraps


def cache(func: Callable) -> Callable:
    stored = {}

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (args, frozenset(kwargs.items()))
        if key in stored:
            print("Getting from cache")
            return stored[key]
        print("Calculating new result")
        result = func(*args, **kwargs)
        stored[key] = result
        return result

    return wrapper
