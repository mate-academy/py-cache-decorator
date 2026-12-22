from typing import Callable, Any
from functools import wraps


def cache(func: Callable) -> Callable:
    results = {}

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        arguments = (args, tuple(sorted(kwargs.items())))

        if arguments in results:
            print("Getting from cache")
            return results[arguments]

        print("Calculating new result")
        result = func(*args, **kwargs)
        results[arguments] = result

        return result

    return wrapper
