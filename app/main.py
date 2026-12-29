from typing import Callable


def cache(func: Callable) -> Callable:
    cashed_functions = {}

    def wrapper(*args) -> None:
        if args not in cashed_functions:
            print("Calculating new result")
            cashed_functions[args] = func(*args)
            return cashed_functions[args]
        else:
            print("Getting from cache")
            return cashed_functions[args]

    return wrapper
