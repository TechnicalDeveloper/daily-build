# solution.py

def deep_merge(base: dict, *overlays: dict) -> dict:
    '''Return a new dictionary merging base and all overlays recursively.

    Conflicting keys are resolved by merging dict values recursively; otherwise
    the value from the later overlay wins. The input dicts are not mutated.
    '''
    result = dict(base)
    for overlay in overlays:
        for key, value in overlay.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = deep_merge(result[key], value)
            else:
                result[key] = value
    return result
