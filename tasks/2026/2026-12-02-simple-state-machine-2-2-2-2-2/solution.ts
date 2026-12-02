export type State = string;
export type Event = string;
export type Transitions = Record<State, Record<Event, State>>;

export class StateMachine {
  private currentState: State;
  private transitions: Transitions;

  constructor(initialState: State, transitions: Transitions) {
    this.currentState = initialState;
    this.transitions = transitions;
  }

  send(event: Event): State {
    const transitionsFromCurrent = this.transitions[this.currentState];
    if (!transitionsFromCurrent) {
      throw new Error(`No transitions defined for state "${this.currentState}"`);
    }
    const nextState = transitionsFromCurrent[event];
    if (nextState === undefined) {
      throw new Error(`Event "${event}" not allowed from state "${this.currentState}"`);
    }
    this.currentState = nextState;
    return this.currentState;
  }

  getState(): State {
    return this.currentState;
  }
}
