from typing import Callable, Any
from functools import wraps


def cache(func: Callable) -> Callable:

    cache_storage = {}

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        run_key = (func.__name__, args, tuple(sorted(kwargs.items())))
        if run_key not in cache_storage:
            print("Calculating new result")
            cache_storage[run_key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return cache_storage[run_key]

    return wrapper
