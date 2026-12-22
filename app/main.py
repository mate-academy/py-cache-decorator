from functools import wraps
from typing import Any, Callable


def cache(func: Callable) -> Callable:
    stored_results = {}

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (args, tuple(sorted(kwargs.items())))
        if key not in stored_results:
            print("Calculating new result")
            stored_results[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return stored_results[key]

    return wrapper
