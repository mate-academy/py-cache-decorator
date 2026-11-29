from typing import Callable, Any


def cache(func: Callable) -> Callable:
    local_cache = {}

    def wrapper(*args, **kwargs) -> Any:
        key = (args, tuple(sorted(kwargs.items())))

        if key in local_cache:
            print("Getting from cache")
            return local_cache[key]

        print("Calculating new result")
        result = func(*args, **kwargs)
        local_cache[key] = result
        return result
    return wrapper
