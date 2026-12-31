export type State = string;
export type Event = string;

export class StateMachine<S extends State = string, E extends Event = string> {
  private current: S;
  private transitions: Map<S, Map<E, S>>;

  constructor(initialState: S, transitions: Record<S, Partial<Record<E, S>>>) {
    this.current = initialState;
    this.transitions = new Map();
    for (const state of Object.keys(transitions) as S[]) {
      const eventMap = transitions[state];
      const inner = new Map<E, S>();
      for (const event of Object.keys(eventMap) as E[]) {
        inner.set(event, eventMap[event] as S);
      }
      this.transitions.set(state, inner);
    }
  }

  getCurrentState(): S {
    return this.current;
  }

  canTransition(event: E): boolean {
    const map = this.transitions.get(this.current);
    return !!map && map.has(event);
  }

  transition(event: E): S {
    if (!this.canTransition(event)) {
      throw new Error(`Invalid transition from ${String(this.current)} on event ${String(event)}`);
    }
    const map = this.transitions.get(this.current)!;
    this.current = map.get(event)!;
    return this.current;
  }

  reset(initialState: S): void {
    this.current = initialState;
  }
}
