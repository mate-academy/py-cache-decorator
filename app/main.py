from typing import Callable


def cache(func: Callable) -> Callable:
    # Write your code here\
    cache_result = {}

    def wrapper(*args) -> Callable:

        if args not in cache_result:
            cache_result[args] = func(*args)
            print("Calculating new result")
            return cache_result[args]
        else:
            print("Calculating from cache")
            return cache_result[args]
    return wrapper


