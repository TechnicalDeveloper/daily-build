# Path Glob Matcher

Implement a function `match(pattern: str, path: str) -> bool` that determines if the given `path` matches the glob `pattern`. The pattern uses `/` as separator and supports:
- `*` matches any sequence of non-separator characters (i.e., within a single path segment)
- `?` matches any single non-separator character
- `**` matches any sequence of characters, including `/`, effectively matching zero or more path segments

The pattern must match the entire path. Edge cases to respect:
- Empty pattern and/or empty path.
- `**` at the beginning, middle, or end of the pattern.
- Multiple `**` in the pattern.
- `*` and `?` must not cross `/` boundaries.
