# Rolling Hash Sliding Window

Implement a `RollingHash` class for a fixed-size sliding window over a string.

The hash is a polynomial rolling hash:

`h(s) = (ord(s[0]) * BASE ** (k - 1) + ord(s[1]) * BASE ** (k - 2) + ... + ord(s[k - 1])) % MOD`

with `BASE = 256` and `MOD = 1_000_000_007`.

Signature:

```python
class RollingHash:
    def __init__(self, text: str, window_size: int) -> None: ...
    def hash(self) -> int: ...
    def slide(self) -> None: ...
```

`hash()` returns the current hash; `slide()` moves the window one character to the right.

Edge cases to respect:
- `window_size` must be positive and not larger than `len(text)`, otherwise raise `ValueError`.
- If `window_size == len(text)`, the initial hash is valid but calling `slide()` must raise `IndexError`.
- `slide()` must raise `IndexError` when called on the last possible window.
