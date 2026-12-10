from typing import Any, Callable


def cache(func: Callable) -> Callable:
    results = {}

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (args, tuple(sorted(kwargs.items())))
        if key in results:
            print("Getting from cache")
            return results[key]
        else:
            print("Calculating new result")
            results[key] = func(*args, **kwargs)
            return results[key]
    return wrapper
