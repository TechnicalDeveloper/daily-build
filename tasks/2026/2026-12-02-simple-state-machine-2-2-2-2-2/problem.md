# Simple State Machine

Implement a simple state machine as a TypeScript class.

## Signature

```typescript
export type State = string;
export type Event = string;
export type Transitions = Record<State, Record<Event, State>>;

export class StateMachine {
  constructor(initialState: State, transitions: Transitions);
  send(event: Event): State;
  getState(): State;
}
```

## Behavior

- `send(event)` processes an event, transitioning from the current state to the next state.
- If the event is not allowed from the current state, throw an `Error` with a descriptive message.
- If the current state has no transitions defined, throw similarly.
- `send` returns the new state.
- `getState()` returns the current state.

## Edge Cases

- Unknown event from a state (no matching transition) must throw.
- After a failed transition, the current state must remain unchanged.
- You must respect the strict types provided.
