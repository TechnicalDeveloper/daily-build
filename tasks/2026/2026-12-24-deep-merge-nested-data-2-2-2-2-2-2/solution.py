def deep_merge(base, override):
    """
    Recursively merge two nested dictionaries.

    - If both values are dicts, merge them recursively.
    - If both values are lists, concatenate them.
    - Otherwise, the override value takes precedence.
    """
    if isinstance(base, dict) and isinstance(override, dict):
        result = base.copy()
        for key, value in override.items():
            if key in result:
                result[key] = deep_merge(result[key], value)
            else:
                result[key] = value
        return result

    if isinstance(base, list) and isinstance(override, list):
        return base + override

    return override
