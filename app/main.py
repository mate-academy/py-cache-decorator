from typing import Callable, Any


def cache(func: Callable) -> Callable:
    local_cache = {}

    def wrapper(*args, **kwargs) -> Any:
        if args in local_cache:
            print("Getting from cache")
            return local_cache[args]

        print("Calculating new result")
        result = func(*args, **kwargs)
        local_cache[args] = result
        return result
    return wrapper
