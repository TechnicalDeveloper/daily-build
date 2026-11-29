# Glob Path Matcher

Implement a glob matcher. Write a function `isMatch(pattern: string, path: string): boolean` that returns `true` if the entire `path` matches the `pattern`, with the following wildcard support:
- `*` matches zero or more characters *except* the path separator `/`.
- `**` matches zero or more characters *including* `/` (i.e., across directory boundaries).
- `?` matches exactly one character that is not `/`.

Matching is **anchored**: both the pattern and the path must match completely. The pattern can contain multiple wildcards, including consecutive `**` (which should behave as a single `**`).

Edge cases to respect:
- An empty pattern matches only the empty path.
- `*` never matches `/`.
- `**` matches any sequence, including the empty sequence and `/`.
- `?` never matches `/`.

Additionally, provide a helper `matchPaths(pattern: string, paths: string[]): string[]` that returns all paths from the given array that match the pattern.

Implement the solution in `solution.ts` with named exports (`isMatch`, `matchPaths`). The code must compile under `--strict` and use no third‑party packages.
