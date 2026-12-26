class CircularBuffer:
    def __init__(self, capacity: int):
        if not isinstance(capacity, int):
            raise TypeError("capacity must be an int")
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.head = 0
        self.count = 0

    def append(self, item):
        if self.count < self.capacity:
            self.buffer[(self.head + self.count) % self.capacity] = item
            self.count += 1
        else:
            self.buffer[self.head] = item
            self.head = (self.head + 1) % self.capacity

    def pop(self):
        if self.count == 0:
            raise IndexError("pop from empty CircularBuffer")
        item = self.buffer[self.head]
        self.buffer[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.count -= 1
        return item

    def peek(self):
        if self.count == 0:
            raise IndexError("peek from empty CircularBuffer")
        return self.buffer[self.head]

    def is_empty(self) -> bool:
        return self.count == 0

    def is_full(self) -> bool:
        return self.count == self.capacity

    def __len__(self) -> int:
        return self.count
