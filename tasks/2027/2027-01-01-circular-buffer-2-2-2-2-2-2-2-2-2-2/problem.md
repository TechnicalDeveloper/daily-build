# Fixed-Capacity Circular Buffer

Implement a fixed-capacity FIFO circular buffer.

Signature:
```python
class CircularBuffer:
    def __init__(self, capacity: int): ...
    def append(self, item: Any) -> None: ...
    def pop(self) -> Any: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[Any]: ...
```

Rules:
- `append(item)` adds to the tail. If the buffer is full, the oldest item is overwritten.
- `pop()` removes and returns the oldest item (FIFO order) and raises `IndexError` when empty.
- `len(buffer)` returns the number of items currently stored; it never exceeds the capacity.
- Iterating the buffer yields items in FIFO order without removing them.

Edge cases to respect:
- Appending beyond capacity overwrites the oldest item and keeps `len(buffer)` at capacity.
- Popping from an empty buffer raises `IndexError`, not `AttributeError` or `StopIteration`.
- A buffer with capacity `1` always stores only the most recently appended item.
- Capacity must be a positive integer; invalid values raise `ValueError` (or `TypeError` for non-int).
