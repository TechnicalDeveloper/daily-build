# Deep Merge Nested Dictionaries

Implement a function `deep_merge(base, *overlays)` that merges two or more nested dictionaries into a new dictionary.

Signature: `def deep_merge(base: dict, *overlays: dict) -> dict`

Rules:
- If both conflicting values are dicts, merge them recursively.
- If one or both are not dicts, the value from the last overlay wins.
- The input dictionaries must not be mutated.

Edge cases to respect:
- Recursively merge nested dictionaries, not just top-level keys.
- A non-dict value should override any existing value, including a dict.
- Merge three or more dictionaries with later overlays taking precedence.
