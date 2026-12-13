# Simple Key-Value Text Parser

Implement a parser for a simple text format containing lines of `key: value` pairs. The function `parseText(text: string): Record<string, string>` takes a multi-line string and returns an object mapping keys to values. The parser must:

- Ignore empty lines and lines starting with `#` (comments).
- Trim whitespace from both keys and values.
- Use the first colon in a line as the delimiter; any subsequent colons are part of the value.
- Skip lines that do not contain a colon.
- If a key appears multiple times, the last value overrides earlier ones.

Edge cases to respect:
- Input with only comments or blank lines returns an empty object.
- Values can be empty (e.g., `foo:`).
- Keys and values may have leading/trailing spaces that should be removed.
