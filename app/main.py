from typing import Any, Callable


def cache(func: Callable) -> Callable:
    cache_dict = {}
    def wrapped(*args: Any, **kwargs: Any) -> Any:
       key = (args, tuple(sorted(kwargs.items())))
       if  key in cache_dict:
            print("Getting from cache")
            return cache_dict[key]

       print("Calculating new result")
       result = func(*args, **kwargs)
       cache_dict[key] = result

       return result

    return wrapped



@cache
def long_time_func(a: int, b: int, c: int) -> int:
    return (a ** b ** c) % (a * c)

@cache
def long_time_func_2(n_tuple: tuple, power: int) -> int:
    return [number ** power for number in n_tuple]




