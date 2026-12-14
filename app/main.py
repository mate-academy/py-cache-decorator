from functools import wraps
from typing import Callable
from typing import Any


def cache(func: Callable) -> Callable:
    cached_results = {}

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (args, tuple(sorted(kwargs.items())))

        if key not in cached_results:
            print("Calculating new result")
            cached_results[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")

        return cached_results[key]

    return wrapper
