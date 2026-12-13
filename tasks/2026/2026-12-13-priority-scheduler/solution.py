import heapq


class PriorityScheduler:
    """A priority queue based task scheduler."""

    def __init__(self):
        self._heap = []
        self._counter = 0

    def add_task(self, priority, task):
        """Add a task with the given priority (lower value = higher priority)."""
        heapq.heappush(self._heap, (priority, self._counter, task))
        self._counter += 1

    def peek(self):
        """Return the highest-priority task without removing it."""
        if self._heap:
            return self._heap[0][2]
        return None

    def pop(self):
        """Remove and return the highest-priority task."""
        if self._heap:
            return heapq.heappop(self._heap)[2]
        return None

    def is_empty(self):
        """Return True if the scheduler has no tasks."""
        return not self._heap

    def count(self):
        """Return the number of queued tasks."""
        return len(self._heap)
