from typing import Callable, Any


def cache(func: Callable) -> Callable:
    storage = {}

    def wrapper(*args: Any) -> Any:
        if args in storage:
            print("Getting from cache")
            return storage[args]

        print("Calculating new result")
        result = func(*args)
        storage[args] = result
        return result
    return wrapper


@cache
def long_time_func(letter_a: int, letter_b: int, letter_c: int) -> int:
    return (letter_a ** letter_b ** letter_c) % (letter_a * letter_c)


@cache
def long_time_func_2(n_tuple: tuple, power: int) -> list:
    return [number ** power for number in n_tuple]
