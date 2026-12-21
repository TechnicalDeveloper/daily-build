# Deep Merge Nested Dictionaries

Implement a function `deep_merge(base, override)` that recursively merges two dictionaries.

- `base` and `override` are dictionaries.
- If both values for a key are dictionaries, merge them recursively.
- Otherwise, the value from `override` wins (even if it is a non-dict and the base value is a dict).
- The function must not modify the input dictionaries; return a new merged dictionary.

Signature: `def deep_merge(base: dict, override: dict) -> dict`

Edge cases:
- Empty dictionaries in override should not replace non-empty nested dictionaries.
- Scalar values override dicts.
- The original dictionaries remain unchanged.
