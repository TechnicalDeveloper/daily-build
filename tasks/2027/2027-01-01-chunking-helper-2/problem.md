# Chunking Helper

Write a generator function `chunk(iterable, size)` that takes an iterable and a positive integer `size`, and yields lists of at most `size` consecutive items. It must work with any iterable, including iterators.

Edge cases to respect:
- Empty iterable yields nothing.
- If `size` is larger than the total number of items, yield a single batch containing all items.
- If `size` is zero or negative, raise `ValueError`.
