# Glob Pattern Matcher

Implement a function `glob_match(pattern: str, string: str) -> bool` that returns True if `string` matches `pattern`, according to the following rules:

- `*` matches any sequence of characters (including the empty sequence).
- `?` matches exactly one character.
- All other characters match themselves.

Edge cases to consider:
- Empty pattern and empty string: `''` matches `''`.
- `*` should match an empty string.
- Consecutive `*`s should behave like a single `*` (e.g., `a**b` is equivalent to `a*b`).
- The pattern may be longer than the string without matching (e.g., `abc` does not match `ab`).
