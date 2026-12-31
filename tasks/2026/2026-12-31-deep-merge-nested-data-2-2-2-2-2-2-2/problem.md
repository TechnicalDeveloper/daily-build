# Deep Merge Nested Dictionaries

Write a function `deep_merge(base, override)` that recursively merges two dictionaries. The result is a new dictionary: keys from `override` overwrite those in `base`, except when both values are dictionaries, in which case they are merged recursively. Non-dict values from `override` replace corresponding values in `base`. The function must not modify the input dictionaries.

Edge cases:
- When a key exists in both and both values are dicts, merge them.
- When a key exists in both and either value is not a dict, the override value wins.
- Lists and other types are replaced, not merged.
- Inputs must not be mutated.

Signature: `def deep_merge(base: dict, override: dict) -> dict`
