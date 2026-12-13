# Priority Scheduler

Implement a priority queue based task scheduler.

Build a class `PriorityScheduler` with the following interface:

- `add_task(priority, task)` – insert a task with an integer priority. Lower values indicate higher priority.
- `peek()` – return the highest-priority task without removing it, or `None` if empty.
- `pop()` – remove and return the highest-priority task, or `None` if empty.
- `is_empty()` – return `True` if no tasks remain, otherwise `False`.
- `count()` – return the number of queued tasks.

Tasks are strings, but the queue should work with any hashable/immutable value.

Edge cases to respect:
- When priorities are equal, tasks must be popped in the order they were added (FIFO).
- Calling `peek()` must not remove the task or change the queue order.
- Calling `peek()` or `pop()` on an empty scheduler must return `None` without raising.
