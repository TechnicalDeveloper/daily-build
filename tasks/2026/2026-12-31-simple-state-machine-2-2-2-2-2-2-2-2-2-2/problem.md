# Simple State Machine

Implement a simple state machine class `StateMachine` that manages states and transitions. It should be generic over state and event types (use `string` by default).

Signature:
```ts
class StateMachine<S extends string = string, E extends string = string> {
  constructor(initialState: S, transitions: Record<S, Partial<Record<E, S>>>);
  getCurrentState(): S;
  canTransition(event: E): boolean;
  transition(event: E): S; // throws on invalid transition
  reset(initialState: S): void;
}
```

Edge cases to respect:
- Transitioning with an invalid event must throw an Error.
- `canTransition` should return `false` for any event not allowed from the current state.
- The transition table may have states with no outgoing transitions; this should not break anything.
- All methods must be type-safe and compile under TypeScript strict mode.
