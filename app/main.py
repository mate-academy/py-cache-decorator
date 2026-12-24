from typing import Any, Callable


def cache(func: Callable) -> Callable:
    cached = {}

    def inner(*args, **kwargs) -> Any:
        key = (args, tuple(sorted(kwargs.items())))
        if key in cached:
            print("Getting from cache")
            return cached[key]

        print("Calculating new result")
        cached[key] = func(*args, **kwargs)
        return cached[key]

    return inner
