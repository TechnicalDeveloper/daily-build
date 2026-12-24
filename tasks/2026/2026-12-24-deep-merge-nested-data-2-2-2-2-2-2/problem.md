# Deep Merge Nested Dictionaries

Implement a function `deep_merge(base, override)` that recursively merges two nested dictionaries.

**Signature:** `def deep_merge(base: dict, override: dict) -> dict`

**Behavior:**
- If both values for a key are dictionaries, merge them recursively.
- If both values are lists, concatenate them (base list first, then override list).
- For any other type (including scalars, `None`, or conflicting types), the override value replaces the base value.
- The original dictionaries are not modified; a new merged dictionary is returned.

**Edge cases to consider:**
1. Nested dictionaries with overlapping keys should be merged at all depths.
2. When one value is a list and the other is a non-list, the non-list override should win (no concatenation).
3. If the base value is not a dictionary but the override is, the override dictionary should be used as-is.
