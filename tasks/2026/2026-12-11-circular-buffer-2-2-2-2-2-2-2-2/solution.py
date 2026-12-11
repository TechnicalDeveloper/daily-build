class CircularBuffer:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.head = 0  # index of oldest element
        self.tail = 0  # index where next element will be written
        self.count = 0

    def append(self, item):
        if self.count == self.capacity:
            # overwrite oldest: move head forward
            self.head = (self.head + 1) % self.capacity
        else:
            self.count += 1
        self.buffer[self.tail] = item
        self.tail = (self.tail + 1) % self.capacity

    def pop(self):
        if self.count == 0:
            raise IndexError("pop from empty circular buffer")
        item = self.buffer[self.head]
        self.head = (self.head + 1) % self.capacity
        self.count -= 1
        return item

    def peek(self):
        if self.count == 0:
            raise IndexError("peek from empty circular buffer")
        return self.buffer[self.head]

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.capacity

    def size(self):
        return self.count
