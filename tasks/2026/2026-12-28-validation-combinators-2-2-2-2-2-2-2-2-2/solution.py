from typing import Any, Callable, List, Tuple, Type

Validator = Callable[[Any], Tuple[Any, List[str]]]

def success(value: Any) -> Validator:
    def validate(_: Any) -> Tuple[Any, List[str]]:
        return value, []
    return validate

def failure(error: str) -> Validator:
    def validate(_: Any) -> Tuple[Any, List[str]]:
        return None, [error]
    return validate

def all_of(*validators: Validator) -> Validator:
    def validate(value: Any) -> Tuple[Any, List[str]]:
        current = value
        errors = []
        for v in validators:
            current, errs = v(current)
            if errs:
                errors.extend(errs)
                return None, errors
        return current, errors
    return validate

def any_of(*validators: Validator) -> Validator:
    def validate(value: Any) -> Tuple[Any, List[str]]:
        errors = []
        for v in validators:
            val, errs = v(value)
            if not errs:
                return val, []
            errors.extend(errs)
        return None, errors
    return validate

def optional(validator: Validator) -> Validator:
    def validate(value: Any) -> Tuple[Any, List[str]]:
        if value is None:
            return None, []
        return validator(value)
    return validate

def map(validator: Validator, func: Callable[[Any], Any]) -> Validator:
    def validate(value: Any) -> Tuple[Any, List[str]]:
        val, errs = validator(value)
        if errs:
            return None, errs
        return func(val), []
    return validate

def bind(validator: Validator, func: Callable[[Any], Validator]) -> Validator:
    def validate(value: Any) -> Tuple[Any, List[str]]:
        val, errs = validator(value)
        if errs:
            return None, errs
        return func(val)(val)
    return validate

def is_type(t: Type) -> Validator:
    def validate(value: Any) -> Tuple[Any, List[str]]:
        if isinstance(value, t):
            return value, []
        return None, [f"expected {t.__name__}, got {type(value).__name__}"]
    return validate

def min_length(n: int) -> Validator:
    def validate(value: Any) -> Tuple[Any, List[str]]:
        try:
            length = len(value)
        except TypeError:
            return None, [f"expected a value with length at least {n}"]
        if length >= n:
            return value, []
        return None, [f"expected length at least {n}"]
    return validate
