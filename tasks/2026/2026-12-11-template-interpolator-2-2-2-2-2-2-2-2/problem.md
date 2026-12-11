# Template Interpolator

Build a function that substitutes placeholders in a template string with values from a dictionary.

## Signature

`def interpolate(template: str, values: dict) -> str:`

## Rules

- A placeholder is `{key}` where `key` is one or more characters that are not `{` or `}`.
- The placeholder is replaced with `str(values[key])`.
- If `key` is not in `values`, raise `KeyError(key)`.
- To include a literal `{` or `}`, use `{{` or `}}` respectively.
- Any other `{` or `}` that is not part of a valid placeholder or escape sequence is left unchanged.
- An empty placeholder `{}` is not a placeholder and is left unchanged.

## Edge Cases

- Missing keys must raise `KeyError`.
- Non-string values are converted with `str()`.
- Escaped braces must not be interpreted as placeholders.
