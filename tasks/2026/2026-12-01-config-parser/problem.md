# Simple Key-Value Config Parser

Build a parser for a simple text config format. Each non-empty, non-comment line should be `key=value` (or `key = value` with optional spaces). Lines starting with `#` or `;` are comments and ignored. Blank lines are ignored. The parser should return a dictionary mapping keys to values. If a line does not contain an `=` separator, raise a `ValueError` with a descriptive message. Keys and values should be stripped of leading/trailing whitespace. Duplicate keys: the last occurrence wins.

Signature: `def parse_config(text: str) -> dict`

Edge cases to respect:
- Whitespace around the key and value (e.g., `key = value`).
- Lines with '=' inside the value (e.g., `k=a=b` should become `{'k': 'a=b'}`).
- Missing '=' raises `ValueError`.
