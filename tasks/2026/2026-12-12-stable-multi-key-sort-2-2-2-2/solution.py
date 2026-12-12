def multi_sort(items, keys):
    if not keys:
        return list(items)
    keys = list(keys)
    return sorted(items, key=lambda x: tuple(k(x) for k in keys))
