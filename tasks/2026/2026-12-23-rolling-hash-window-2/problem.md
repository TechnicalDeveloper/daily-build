# Rolling Hash with Sliding Window

Implement a class `RollingHash` that maintains a polynomial rolling hash of a sliding window over a string. The class should support:

- `__init__(self, base=256, mod=10**9+7)`: Initialize with given base and prime modulus. The window is initially empty.
- `load(self, s)`: Reset the window to contain exactly the characters of `s`.
- `append(self, ch)`: Add a character to the right end of the window.
- `skip(self, ch)`: Remove the leftmost character of the window. `ch` must be that character.
- `hash(self)`: Return the current hash value as an integer.

The hash is computed as: for a window of length n containing characters c0, c1, ..., c(n-1), the hash is `(ord(c0) * base^(n-1) + ord(c1) * base^(n-2) + ... + ord(c(n-1))) mod mod`.

Edge cases:
- The window may be empty; its hash is 0.
- When skipping from an empty window, raise `ValueError`.
- The base and modulus are coprime (mod is prime) so that modular inverse exists for sliding operations.
- The characters are treated via `ord()`, so any Unicode code point is acceptable.
