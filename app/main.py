from inspect import Parameter, signature
from typing import Any, Callable


def cache(func: Callable) -> Callable:
    results = {}
    func_signature = signature(func)

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        bound = func_signature.bind(*args, **kwargs)
        bound.apply_defaults()
        key = tuple(
            (name, tuple(sorted(value.items())))
            if func_signature.parameters[name].kind == Parameter.VAR_KEYWORD
            else (name, value)
            for name, value in bound.arguments.items()
        )
        if key in results:
            print("Getting from cache")
        else:
            print("Calculating new result")
            results[key] = func(*args, **kwargs)
        return results[key]

    return wrapper
