from typing import Callable


def cache(func: Callable) -> Callable:
    result_dict = {}

    def wrapper(*args: tuple) -> int:
        if args not in result_dict:
            print("Calculating new result")
            result_dict[args] = func(*args)
            return result_dict[args]
        else:
            print("Getting from cache")
            return result_dict[args]
    return wrapper


@cache
def square(number: int) -> int:
    return number * 2


@cache
def cube(number: int) -> int:
    return number ** 3
