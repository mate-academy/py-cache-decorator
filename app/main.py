from typing import Any, Callable
import inspect
from functools import wraps


def cache(func: Callable) -> Callable:
    cache_dict = {}
    signature = inspect.signature(func)

    @wraps(func)
    def wrapped(*args: Any, **kwargs: Any) -> Any:
        bound = signature.bind(*args, **kwargs)
        bound.apply_defaults()
        key = tuple(bound.arguments.items())

        if key in cache_dict:
            print("Getting from cache")
            return cache_dict[key]

        print("Calculating new result")
        result = func(*args, **kwargs)
        cache_dict[key] = result
        return result

    return wrapped


@cache
def long_time_func(
    first_value: int, second_value: int, third_value: int
) -> int:
    return (
        (first_value ** second_value ** third_value)
        % (first_value * third_value)
    )


@cache
def long_time_func_2(n_tuple: tuple, power: int) -> list[int]:
    return [number ** power for number in n_tuple]
