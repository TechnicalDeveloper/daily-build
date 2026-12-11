# Circular Buffer Implementation

# Circular Buffer

Implement a circular buffer (ring buffer) with a fixed capacity. The buffer overwrites the oldest element when full.

## Class Signature

```python
class CircularBuffer:
    def __init__(self, capacity: int): ...
    def append(self, item): ...
    def pop(self): ...
    def peek(self): ...
    def is_empty(self) -> bool: ...
    def is_full(self) -> bool: ...
    def size(self) -> int: ...
```

## Behavior

- `append(item)` adds an item to the buffer. If the buffer is full, the oldest item is overwritten.
- `pop()` removes and returns the oldest item. Raises `IndexError` if empty.
- `peek()` returns the oldest item without removing it. Raises `IndexError` if empty.
- `is_empty()` returns `True` if no items are stored.
- `is_full()` returns `True` if the buffer contains exactly `capacity` items.
- `size()` returns the current number of items.

## Edge Cases

1. `capacity` must be a positive integer; otherwise raise `ValueError`.
2. Popping or peeking from an empty buffer must raise `IndexError`.
3. When full, appending overwrites the oldest element, not raise an error.
