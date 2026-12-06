# Batch List into Chunks

Implement a helper `chunk(items, size)` that splits any iterable into consecutive batches of at most `size` items. It should return a list of lists.

Signature: `chunk(items, size)`

Edge cases to respect:
- If `size` is less than 1, raise `ValueError`.
- If `items` is empty, return `[]`.
- If `size` is larger than the total number of items, return a single batch containing all items.
- The input may be any iterable, including generators, strings, and ranges.
