# Simple State Machine

Implement a simple finite state machine.

Create a class `StateMachine` with the signature:

    StateMachine(states, initial_state, transitions)

- `states` is an iterable of valid state names.
- `initial_state` is the state the machine starts in.
- `transitions` is a dictionary mapping `(current_state, event)` tuples to the next state name.

The machine must expose:

- `state` property: current state
- `send(event)`: process the event, transition to the next state, and return the new state
- `reset()`: go back to `initial_state`

Respect these edge cases:

- `initial_state` not in `states` raises `ValueError`
- a transition source or destination not in `states` raises `ValueError`
- `send(event)` with no transition from the current state raises `ValueError`
