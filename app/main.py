from functools import wraps
from typing import Any, Callable


def cache(func: Callable) -> Callable:
    cached_results: dict = {}

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (args, frozenset(kwargs.items()))

        if key in cached_results:
            print("Getting from cache")
        else:
            print("Calculating new result")
            cached_results[key] = func(*args, **kwargs)

        return cached_results[key]

    return wrapper
