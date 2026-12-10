# Backpressure-Aware Bounded Queue

Implement a thread-safe bounded queue that respects backpressure. The class `BoundedQueue` should allow producers and consumers to coordinate: if the queue is full, a `put` operation must block until space is available; if the queue is empty, a `get` operation must block until an item is available. Provide both blocking and non-blocking (with timeout) variants, raising `queue.Full` and `queue.Empty` when appropriate.

Signature:
```python
class BoundedQueue:
    def __init__(self, capacity: int): ...
    def put(self, item, block=True, timeout=None): ...
    def get(self, block=True, timeout=None): ...
    def qsize(self) -> int: ...
    def empty(self) -> bool: ...
    def full(self) -> bool: ...
```

Edge cases:
- `capacity` must be positive; raise `ValueError` otherwise.
- Non-positive or zero timeout in blocking mode should be treated as immediate (i.e., behave like `block=False` but still respect the block flag).
- The order of items must be FIFO.
- All methods must be thread-safe; use locks/conditions for synchronization.
