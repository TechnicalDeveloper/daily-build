def is_type(expected_type):
    def validator(value):
        if type(value) is expected_type:
            return []
        return [f"expected {expected_type.__name__}, got {type(value).__name__}"]
    return validator

def one_of(*allowed):
    def validator(value):
        if value in allowed:
            return []
        return [f"must be one of {allowed}"]
    return validator

def optional(validator):
    def v(value):
        if value is None:
            return []
        return validator(value)
    return v

def list_of(item_validator):
    def validator(value):
        if not isinstance(value, list):
            return ["expected a list"]
        errors = []
        for i, item in enumerate(value):
            item_errors = item_validator(item)
            for err in item_errors:
                errors.append(f"item {i}: {err}")
        return errors
    return validator

def all_of(*validators):
    def validator(value):
        errors = []
        for v in validators:
            errors.extend(v(value))
        return errors
    return validator

def any_of(*validators):
    def validator(value):
        all_errors = []
        for v in validators:
            errors = v(value)
            if not errors:
                return []
            all_errors.extend(errors)
        return all_errors
    return validator
