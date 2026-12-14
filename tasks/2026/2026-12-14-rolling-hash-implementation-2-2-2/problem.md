# Rolling Hash Implementation

Implement a `RollingHash` class that computes a polynomial rolling hash for a substring of fixed length. The class should support O(1) sliding window updates. Provide the following methods:

- `__init__(self, text: str, window_size: int, base: int = 256, mod: int = 10**9+7)` – initialise the rolling hash for the first `window_size` characters. Raise `ValueError` if `window_size` is negative or exceeds `len(text)`.
- `get_current_hash(self) -> int` – return the hash of the current window.
- `slide(self) -> int` – move the window one character to the right and return the new hash. Raise `IndexError` if the window is already at the end.
- `hash_at(self, start: int) -> int` – return the hash for the window starting at position `start` (computed directly, O(window_size)). Raise `IndexError` if the window is out of bounds.

Edge cases to respect:
- The modulo operation must always produce non-negative results (i.e., handle negative intermediate values correctly).
- `window_size = 0` is allowed: hash of an empty substring is `0`; `slide()` is meaningless and should raise `IndexError`.
- The default `base = 256` is appropriate for ASCII; characters are converted with `ord()`.
