# Simple State Machine

Build a minimal finite state machine.

Implementation:
- `StateMachine(initial_state)` creates a machine in `initial_state`.
- `sm.add_transition(state, event, next_state)` defines a transition.
- `sm.trigger(event)` checks the transition table for the current state and event. If found, changes the current state and returns the new state. If not found, raises `ValueError`.
- `sm.state` returns the current state.

Edge cases to respect:
1. An unknown event for the current state must raise `ValueError`.
2. A failed `trigger` must not change the current state.
3. Transitions can define state/event pairs for states other than the current one; they should be available later.
