from typing import Callable


def cache(func: Callable) -> Callable:
    calculated = {}

    def inner(*args) -> int:
        key = str(args)

        if key in calculated:
            print("Getting from cache")
            return calculated[key]
        else:
            print("Calculating new result")
            calculated[key] = func(*args)
            return calculated[key]

    return inner
