# Template Interpolator

Build a template interpolator function. Implement `interpolate(template: str, values: dict) -> str` that scans a template for placeholders like `{key}` and replaces them with the string form of the corresponding value from `values`.

Rules:
- If `key` is missing from `values`, leave `{key}` intact.
- To output a literal brace, double it: `{{` becomes `{` and `}}` becomes `}`. These doubled braces are never treated as placeholders.
- Values are converted with `str()` when replacing.

Edge cases:
- Unknown placeholders
- Escaped braces (`{{name}}` should produce `{name}`, not interpolate)
- Repeated placeholders and non-string values.
