import re

_PLACEHOLDER_RE = re.compile(r'\{\{|\}\}|\{([A-Za-z_][A-Za-z0-9_]*)\}')

def interpolate(template: str, values: dict) -> str:
    def repl(match):
        if match.group(0) == '{{':
            return '{'
        if match.group(0) == '}}':
            return '}'
        key = match.group(1)
        if key in values:
            return str(values[key])
        return match.group(0)
    return _PLACEHOLDER_RE.sub(repl, template)
