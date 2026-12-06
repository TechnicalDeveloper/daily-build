# Simple State Machine

Implement a `StateMachine` class that models a finite state machine.

**Signature**

`StateMachine(states, initial_state, transitions)`

- `states`: a list of valid state names (strings)
- `initial_state`: the starting state, must be in `states`
- `transitions`: a dictionary mapping `(state, event)` tuples to the target state.

The class has:
- `transition(event)`: change state if the current state and event match a transition, otherwise raise `ValueError`.
- `get_state()`: return the current state.
- `reset()`: set state back to the initial state.

**Edge Cases**

1. `initial_state` not in `states` should raise `ValueError` at construction.
2. A transition that is not defined for the current state should raise `ValueError`.
3. After `reset()`, the state should be the original initial state.
