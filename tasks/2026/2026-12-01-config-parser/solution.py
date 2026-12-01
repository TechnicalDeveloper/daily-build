def parse_config(text: str) -> dict:
    result = {}
    for line_no, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped[0] in '#;':
            continue
        if '=' not in stripped:
            raise ValueError(f"Invalid line {line_no}: missing '='")
        key, value = stripped.split('=', 1)
        key = key.strip()
        value = value.strip()
        result[key] = value
    return result
