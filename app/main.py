from typing import Callable


def cache(func: Callable) -> Callable:
    saved_results = {}
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key in saved_results:
            print("Getting from cache")
            return saved_results[key]
        else:
            print("Calculating new result")
            result = func(*args, **kwargs)
            saved_results[key] = result
            return result
    return wrapper



