# Rolling Hash Window

Implement a `RollingHash` class that maintains the polynomial rolling hash of a fixed-size sliding window over a string.

Signature:

```python
class RollingHash:
    def __init__(self, text: str, window_size: int): ...
    def hash(self) -> int: ...
    def next(self) -> int: ...
```

The hash of a window `s` is:

`h(s) = (ord(s[0]) * B^(k-1) + ord(s[1]) * B^(k-2) + ... + ord(s[k-1])) % M`

where `B = 257` and `M = 1_000_000_007`.

`hash()` returns the current window's hash. `next()` advances the window by one character, updates the hash in O(1), and returns the new hash.

Edge cases:
- `window_size <= 0` or `window_size > len(text)` must raise `ValueError`.
- Calling `next()` when no more windows remain must raise `IndexError`.
- `hash()` must not mutate state.
