def interpolate(template: str, values: dict) -> str:
    result = []
    i = 0
    n = len(template)
    while i < n:
        ch = template[i]
        if ch == '{':
            if i + 1 < n and template[i + 1] == '{':
                result.append('{')
                i += 2
                continue
            end = template.find('}', i + 1)
            if end != -1:
                key = template[i + 1:end]
                if key and '{' not in key:
                    if key not in values:
                        raise KeyError(key)
                    result.append(str(values[key]))
                    i = end + 1
                    continue
            result.append('{')
            i += 1
        elif ch == '}':
            if i + 1 < n and template[i + 1] == '}':
                result.append('}')
                i += 2
                continue
            result.append('}')
            i += 1
        else:
            result.append(ch)
            i += 1
    return ''.join(result)
