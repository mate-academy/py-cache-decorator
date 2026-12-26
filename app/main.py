from typing import Callable, Any


def cache(func: Callable) -> Callable:
    result = {}
    def wrapper(*args, **kwargs)-> Any:
        data = args
        if data not in result :
            print("Calculating new result")
            result[data] = func(*args, **kwargs)
            return result[data]
        else:
            print("Getting from cache ")
            return result[data]

