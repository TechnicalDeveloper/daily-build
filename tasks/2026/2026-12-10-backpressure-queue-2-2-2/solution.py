from collections import deque
import threading
import time
from queue import Full, Empty

class BoundedQueue:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.queue = deque()
        self.cond = threading.Condition()

    def put(self, item, block=True, timeout=None):
        with self.cond:
            if not block:
                if len(self.queue) >= self.capacity:
                    raise Full
            else:
                if timeout is not None and timeout < 0:
                    raise ValueError("timeout must be non-negative")
                deadline = time.monotonic() + timeout if timeout is not None else None
                while len(self.queue) >= self.capacity:
                    if deadline is None:
                        self.cond.wait()
                    else:
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            raise Full
                        self.cond.wait(remaining)
            self.queue.append(item)
            self.cond.notify()

    def get(self, block=True, timeout=None):
        with self.cond:
            if not block:
                if not self.queue:
                    raise Empty
            else:
                if timeout is not None and timeout < 0:
                    raise ValueError("timeout must be non-negative")
                deadline = time.monotonic() + timeout if timeout is not None else None
                while not self.queue:
                    if deadline is None:
                        self.cond.wait()
                    else:
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            raise Empty
                        self.cond.wait(remaining)
            item = self.queue.popleft()
            self.cond.notify()
            return item

    def qsize(self):
        with self.cond:
            return len(self.queue)

    def empty(self):
        with self.cond:
            return len(self.queue) == 0

    def full(self):
        with self.cond:
            return len(self.queue) >= self.capacity
