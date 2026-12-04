# Simple State Machine

Implement a minimal finite state machine.

The machine is initialized with:
- `states`: a list/tuple of valid state names.
- `initial_state`: the starting state.
- `transitions`: a dict mapping `(source_state, event)` -> `destination_state`.

Signature:

```python
class StateMachine:
    def __init__(self, states, initial_state, transitions):
        # validates states and transitions
        ...

    def send(self, event):
        # processes event
        ...

    @property
    def state(self):
        # returns current state
        ...
```

Edge cases to respect:
- `initial_state` must be one of `states`, otherwise raise `ValueError`.
- Every source and destination state in `transitions` must be in `states`; otherwise raise `ValueError`.
- If `send` receives an event that has no transition from the current state, raise `ValueError` and leave the state unchanged.
