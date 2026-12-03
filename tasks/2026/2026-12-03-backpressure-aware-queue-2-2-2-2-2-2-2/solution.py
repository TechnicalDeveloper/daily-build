import threading
import queue
import time

class BoundedQueue:
    def __init__(self, maxsize):
        if maxsize <= 0:
            raise ValueError("maxsize must be positive")
        self.maxsize = maxsize
        self._items = []
        self._cond = threading.Condition()

    def put(self, item, block=True, timeout=None):
        with self._cond:
            if not block:
                if len(self._items) >= self.maxsize:
                    raise queue.Full
            else:
                if timeout is not None and timeout < 0:
                    raise ValueError("timeout must be non-negative")
                if timeout is None:
                    self._cond.wait_for(lambda: len(self._items) < self.maxsize)
                else:
                    deadline = time.monotonic() + timeout
                    remaining = timeout
                    while len(self._items) >= self.maxsize:
                        self._cond.wait(remaining)
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            raise queue.Full
            self._items.append(item)
            self._cond.notify()

    def get(self, block=True, timeout=None):
        with self._cond:
            if not block:
                if not self._items:
                    raise queue.Empty
            else:
                if timeout is not None and timeout < 0:
                    raise ValueError("timeout must be non-negative")
                if timeout is None:
                    self._cond.wait_for(lambda: self._items)
                else:
                    deadline = time.monotonic() + timeout
                    remaining = timeout
                    while not self._items:
                        self._cond.wait(remaining)
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            raise queue.Empty
            item = self._items.pop(0)
            self._cond.notify()
            return item

    def qsize(self):
        with self._cond:
            return len(self._items)

    def empty(self):
        with self._cond:
            return len(self._items) == 0

    def full(self):
        with self._cond:
            return len(self._items) == self.maxsize
