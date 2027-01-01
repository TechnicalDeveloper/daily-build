from typing import Any, Iterator


class CircularBuffer:
    'Fixed-capacity FIFO buffer that overwrites when full.'

    def __init__(self, capacity: int):
        if not isinstance(capacity, int):
            raise TypeError('capacity must be an int')
        if capacity <= 0:
            raise ValueError('capacity must be positive')
        self.capacity = capacity
        self._data = [None] * capacity
        self._head = 0
        self._size = 0

    def append(self, item: Any) -> None:
        if self._size == self.capacity:
            self._data[self._head] = item
            self._head = (self._head + 1) % self.capacity
        else:
            tail = (self._head + self._size) % self.capacity
            self._data[tail] = item
            self._size += 1

    def pop(self) -> Any:
        if self._size == 0:
            raise IndexError('pop from empty circular buffer')
        item = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self.capacity
        self._size -= 1
        return item

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Any]:
        for offset in range(self._size):
            yield self._data[(self._head + offset) % self.capacity]
