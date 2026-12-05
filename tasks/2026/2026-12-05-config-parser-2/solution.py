import re

_KEY_RE = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')

def parse_config(text: str) -> dict[str, str]:
    config: dict[str, str] = {}
    for line_number, raw_line in enumerate(text.splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith('#'):
            continue
        if '=' not in line:
            raise ValueError(f"line {line_number}: missing '=': {raw_line!r}")
        key_part, value_part = line.split('=', 1)
        key = key_part.strip()
        if not _KEY_RE.fullmatch(key):
            raise ValueError(f"line {line_number}: invalid key: {key!r}")
        value = _parse_value(value_part, line_number)
        config[key] = value
    return config

def _parse_value(value_part: str, line_number: int) -> str:
    value = value_part.strip()
    if not value:
        return ''
    first = value[0]
    if first in ('"', "'"):
        return _parse_quoted(value, first, line_number)
    return value

def _parse_quoted(value: str, quote: str, line_number: int) -> str:
    chars: list[str] = []
    i = 1
    while i < len(value):
        ch = value[i]
        if ch == quote:
            if i != len(value) - 1:
                raise ValueError(
                    f"line {line_number}: unexpected characters after closing quote: {value!r}"
                )
            return ''.join(chars)
        if ch == '\\' and i + 1 < len(value):
            nxt = value[i + 1]
            if nxt in ('\\', quote):
                chars.append(nxt)
                i += 2
                continue
            chars.append(ch)
            i += 1
            continue
        chars.append(ch)
        i += 1
    raise ValueError(f"line {line_number}: unterminated quoted value: {value!r}")
