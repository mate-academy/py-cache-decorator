from typing import Any, Callable


def cache(func: Callable) -> Callable:
    cached = {}

    def inner(*args, **kwargs) -> Any:
        if args in cached:
            print("Getting from cache")
            return cached[args]
        else:
            res = func(*args, **kwargs)
            cached[args] = res
            print("Calculating new result")
            return res

    return inner
