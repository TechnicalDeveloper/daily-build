# Parse a simple key-value config text

Write a function `parse_config(text: str) -> dict[str, str]` that parses a simple key-value config format.

Rules:
- Lines are separated by `\n`.
- Blank lines are ignored.
- Lines whose first non-whitespace character is `#` are full-line comments and are ignored.
- Each config line must contain `=`. Split on the first `=` only.
- The key is the part before `=`, stripped of surrounding whitespace. It must match `[A-Za-z_][A-Za-z0-9_]*`.
- The value is the part after `=`, stripped of surrounding whitespace.
- If the value starts with a single quote `'` or double quote `"`, it must be a fully quoted value. The closing quote must be the last character of the stripped value. Inside quoted values, `\'` and `\"` escape the corresponding quote, and `\\` escapes a backslash. Other backslash sequences are kept literally.
- Bare values are returned as-is after stripping; inline `#` is not a comment.
- Duplicate keys: the last occurrence wins.
- Raise `ValueError` on malformed lines: missing `=`, invalid key, unterminated quoted value, or trailing characters after a closing quote.

Edge cases to respect:
1. Empty input, blank lines, and comment-only input return an empty dict.
2. Quoted values preserve interior spaces and allow embedded quotes of the other kind.
3. Bare values may contain `=`, `#`, spaces, but they are trimmed at the edges.
