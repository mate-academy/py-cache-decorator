from functools import wraps
from typing import Callable, Any


def cache(func: Callable) -> Callable:
    cache_store = {}

    @wraps(func)
    def inner(*args, **kwargs) -> Any:
        func_name = func.__name__
        args_str = "".join(str(args))
        kwargs_str = "".join(str(kwargs))

        key = func_name + args_str + kwargs_str

        cached_result = cache_store.get(key, None)
        if cached_result is not None:
            print("Getting from cache")
            return cached_result
        else:
            print("Calculating new result")
            cache_store[key] = func(*args, **kwargs)
            return cache_store[key]

    return inner
