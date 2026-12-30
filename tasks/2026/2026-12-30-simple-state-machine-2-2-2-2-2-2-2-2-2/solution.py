class StateMachine:
    'A minimal finite state machine.'

    def __init__(self, states, initial_state, transitions):
        self.states = set(states)
        if initial_state not in self.states:
            raise ValueError(f'initial_state {initial_state!r} is not a valid state')

        self.initial_state = initial_state
        self._state = initial_state
        self.transitions = {}

        for (from_state, event), to_state in transitions.items():
            if from_state not in self.states:
                raise ValueError(f'source state {from_state!r} is not a valid state')
            if to_state not in self.states:
                raise ValueError(f'destination state {to_state!r} is not a valid state')
            self.transitions[(from_state, event)] = to_state

    @property
    def state(self):
        return self._state

    def send(self, event):
        key = (self._state, event)
        if key not in self.transitions:
            raise ValueError(f'no transition from {self._state!r} on event {event!r}')
        self._state = self.transitions[key]
        return self._state

    def reset(self):
        self._state = self.initial_state
