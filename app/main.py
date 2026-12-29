from typing import Callable, Any
from inspect import signature, Parameter


def cache(func: Callable) -> Callable:
    results = {}
    func_signature = signature(func)

    def wrapper(*args, **kwargs) -> Any:
        bound_args = func_signature.bind(*args, **kwargs)
        bound_args.apply_defaults()
        normalized_arguments = []

        for name, value in bound_args.arguments.items():
            parameter = func_signature.parameters[name]

            if parameter.kind is Parameter.VAR_KEYWORD:
                value = tuple(sorted(value.items()))

            normalized_arguments.append((name, value))

        key = tuple(normalized_arguments)
        if key not in results:
            print("Calculating new result")
            results[key] = func(*args, **kwargs)
        else:
            print("Getting from cache")
        return results[key]
    return wrapper
