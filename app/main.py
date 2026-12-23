from functools import wraps
from typing import Callable, Any


def cache(func: Callable) -> Callable:
    cache_store = {}

    @wraps(func)
    def inner(*args, **kwargs) -> Any:
        func_name = func.__name__

        args_str = ""
        for arg in args:
            if isinstance(arg, tuple):
                args_str += str(sorted(arg))
            else:
                args_str += str(arg)

        kwargs_str = str(sorted(kwargs))

        key = func_name + args_str + kwargs_str

        if key in cache_store:
            print("Getting from cache")
            return cache_store[key]
        else:
            print("Calculating new result")
            cache_store[key] = func(*args, **kwargs)
            return cache_store[key]

    return inner
