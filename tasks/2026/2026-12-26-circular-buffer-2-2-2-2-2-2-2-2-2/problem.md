# Circular Buffer

Implement a fixed-size circular buffer in `solution.py`.

Signature:

```python
class CircularBuffer:
    def __init__(self, capacity: int):
    def append(self, item):
    def pop(self):
    def peek(self):
    def is_empty(self) -> bool:
    def is_full(self) -> bool:
    def __len__(self) -> int:
```

The buffer stores up to `capacity` items. When full, `append` overwrites the oldest item. `pop` removes and returns the oldest item. `peek` returns the oldest item without removing it.

Edge cases to respect:
- `pop` or `peek` on an empty buffer raises `IndexError`.
- Appending to a full buffer overwrites the oldest item and keeps the length at capacity.
- A buffer with capacity 1 behaves correctly (append always overwrites after the first append).
