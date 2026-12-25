from functools import wraps
import inspect
from typing import Any, Callable


def cache(func: Callable[..., Any]) -> Callable[..., Any]:
    storage: dict[tuple[tuple[str, Any], ...], Any] = {}
    sig = inspect.signature(func)

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()
        key = tuple(bound.arguments.items())

        if key in storage:
            print("Getting from cache")
            return storage[key]

        print("Calculating new result")
        result = func(*args, **kwargs)
        storage[key] = result
        return result

    return wrapper
