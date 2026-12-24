from typing import Callable


def cache(func: Callable) -> Callable:
    cache_result = {}

    def wrapper(*positional, **named) -> Callable:
        key = (positional, tuple(sorted(named.items())))

        if key not in cache_result:
            cache_result[key] = func(*positional, **named)
            print("Calculating new result")
            return cache_result[key]
        else:
            print("Getting from cache")
            return cache_result[key]
    return wrapper
