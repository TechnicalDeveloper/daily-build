# Bounded Blocking Queue

Implement a thread-safe, bounded queue that provides backpressure. The queue has a fixed maximum size; when full, `put` blocks (or raises `queue.Full` if `block=False` or timeout expires). When empty, `get` blocks (or raises `queue.Empty` if `block=False` or timeout expires).

**Signature**

```python
class BoundedQueue:
    def __init__(self, maxsize: int): ...
    def put(self, item, block=True, timeout=None): ...
    def get(self, block=True, timeout=None): ...
    def qsize(self) -> int: ...
    def empty(self) -> bool: ...
    def full(self) -> bool: ...
```

**Edge cases to respect:**
- `maxsize` must be > 0.
- If `timeout` is not `None`, it must be non-negative; otherwise raise `ValueError`.
- When `block=False`, operations must not block; raise `queue.Full` or `queue.Empty` immediately if not possible.
- When `timeout` is used and expires, raise `queue.Full` or `queue.Empty`.
- The queue must be safe for concurrent use by multiple producers and consumers.
