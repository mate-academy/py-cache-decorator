from typing import Callable


def cache(func: Callable) -> Callable:
    cache_storage = {}

    def wrapper(*args: tuple, **kwargs: dict) -> Callable:
        arguments = (args, tuple(sorted(kwargs.items())))

        if arguments in cache_storage:
            print("Getting from cache")
            return cache_storage[arguments]

        print("Calculating new result")
        result = func(*args, **kwargs)
        cache_storage[arguments] = result

        return result

    return wrapper
