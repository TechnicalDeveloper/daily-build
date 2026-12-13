# Glob Path Matcher

Implement a function `match_glob(pattern, path)` that returns `True` if the given `path` matches the shell glob `pattern`. The pattern supports `*` (matches any sequence of characters except `/`), `?` (matches any single character except `/`), character classes `[seq]` and `[!seq]`, and `**` (matches zero or more path components, including across `/`). Both `pattern` and `path` use `/` as the directory separator. The function should not treat leading or trailing slashes specially—they are ignored for matching.

Edge cases to respect:
- `*` does not match across `/`; `**` does.
- `**` as a full path component matches zero or more complete components (e.g., `a/**/b` matches `a/b` and `a/x/b`).
- An empty pattern matches only an empty path; `**` matches any path including empty.
