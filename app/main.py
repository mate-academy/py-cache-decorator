from typing import Any, Callable


def cache(func: Callable) -> Callable:
    results = {}

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        if args in results:
            print("Getting from cache")
            return results[args]
        else:
            print("Calculating new result")
            results[args] = func(*args, **kwargs)
            return results[args]
    return wrapper
