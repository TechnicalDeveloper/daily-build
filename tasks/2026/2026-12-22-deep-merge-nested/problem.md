# Deep Merge Nested Data

# Deep Merge Nested Data

Implement a function `deep_merge(base, override)` that deeply merges two dictionaries. The function should return a new dictionary that combines the data from both inputs, with the following rules:

- If both values at the same key are dictionaries, recursively merge them.
- If both values are lists, concatenate them (base list first, then override list).
- For any other case (e.g., scalars, mixed types, or only one has the key), the override value wins.
- The original dictionaries must not be mutated.

Signature: `def deep_merge(base: dict, override: dict) -> dict`

Edge cases to respect:
1. Nested dictionaries merge recursively, preserving keys from both.
2. List values are concatenated, not replaced.
3. When types conflict (e.g., dict vs scalar), the override value replaces the base value.
