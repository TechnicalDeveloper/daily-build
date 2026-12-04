class StateMachine:
    '''A minimal finite state machine.'''

    def __init__(self, states, initial_state, transitions):
        if initial_state not in states:
            raise ValueError(f'initial_state {initial_state!r} is not in states')
        for (from_state, event), to_state in transitions.items():
            if from_state not in states:
                raise ValueError(f'source state {from_state!r} is not in states')
            if to_state not in states:
                raise ValueError(f'target state {to_state!r} is not in states')
        self._states = tuple(states)
        self._current = initial_state
        self._transitions = dict(transitions)

    @property
    def state(self):
        return self._current

    def send(self, event):
        key = (self._current, event)
        if key not in self._transitions:
            raise ValueError(
                f'no transition from {self._current!r} on event {event!r}'
            )
        self._current = self._transitions[key]
        return self._current
