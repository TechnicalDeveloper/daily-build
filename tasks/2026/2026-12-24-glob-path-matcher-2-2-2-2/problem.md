# Glob Path Matcher

Implement `glob_match(path: str, pattern: str) -> bool` that determines whether a path string matches a glob pattern.

Glob rules:
- `*` matches any sequence of characters within a single path segment (it never matches `/`).
- `?` matches exactly one non-`/` character.
- `**` as a full path segment matches zero or more path segments.
- All other characters match literally.
- Leading, trailing, and repeated slashes are significant; patterns and paths are matched segment by segment.

Edge cases:
1. `**` must be a full segment: `foo/**/bar` matches `foo/bar` and `foo/a/b/bar`, but `foo**bar` is not treated as a recursive wildcard.
2. `*` and `?` never cross `/`: `foo/*.txt` does not match `foo/bar/baz.txt`.
3. Trailing slashes matter: `foo/` does not match `foo`.
