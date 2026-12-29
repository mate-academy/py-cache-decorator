from functools import wraps
from typing import Callable, Any


def cache(func: Callable) -> Callable:
    cache_storage = {}

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache_storage:
            print("Calculating new result")
            cache_storage[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return cache_storage[key]
    return wrapper
