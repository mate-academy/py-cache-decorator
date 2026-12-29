from typing import Callable


def cache(func: Callable) -> Callable:
    cashed_functions = {}

    def wrapper(*args) -> Callable:
        if args not in cashed_functions:
            print("Calculating new result")
            result = func(*args)
            cashed_functions[args] = result
            return result
        else:
            print("Getting from cache")
            return cashed_functions[args]

    return wrapper
