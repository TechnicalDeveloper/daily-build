class StateMachine:
    def __init__(self, states, initial_state, transitions):
        self.states = set(states)
        if initial_state not in self.states:
            raise ValueError(f"initial_state '{initial_state}' not in states")
        self.state = initial_state
        self._initial_state = initial_state
        self.transitions = transitions
        # validate transitions
        for (s, e), t in transitions.items():
            if s not in self.states:
                raise ValueError(f"source state '{s}' not in states")
            if t not in self.states:
                raise ValueError(f"target state '{t}' not in states")

    def transition(self, event):
        key = (self.state, event)
        if key not in self.transitions:
            raise ValueError(f"No transition from '{self.state}' on event '{event}'")
        self.state = self.transitions[key]

    def get_state(self):
        return self.state

    def reset(self):
        self.state = self._initial_state
