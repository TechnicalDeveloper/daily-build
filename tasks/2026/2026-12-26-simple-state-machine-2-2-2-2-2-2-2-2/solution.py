class StateMachine:
    def __init__(self, initial_state):
        self._current = initial_state
        self._transitions = {}

    @property
    def state(self):
        return self._current

    def add_transition(self, state, event, next_state):
        self._transitions[(state, event)] = next_state

    def trigger(self, event):
        key = (self._current, event)
        if key not in self._transitions:
            raise ValueError(f'Invalid event {event!r} for state {self._current!r}')
        self._current = self._transitions[key]
        return self._current
