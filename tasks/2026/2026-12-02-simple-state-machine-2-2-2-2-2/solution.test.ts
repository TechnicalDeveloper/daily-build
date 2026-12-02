import test from "node:test";
import assert from "node:assert";
import { StateMachine } from "./solution";
import type { Transitions } from "./solution";

test("initial state is set correctly", () => {
  const machine = new StateMachine("idle", {});
  assert.strictEqual(machine.getState(), "idle");
});

test("successful transition changes state and returns new state", () => {
  const transitions: Transitions = {
    idle: { start: "running" },
    running: { stop: "idle" },
  };
  const machine = new StateMachine("idle", transitions);
  assert.strictEqual(machine.send("start"), "running");
  assert.strictEqual(machine.getState(), "running");
});

test("invalid event throws an error", () => {
  const transitions: Transitions = {
    idle: { start: "running" },
  };
  const machine = new StateMachine("idle", transitions);
  assert.throws(() => machine.send("stop"), /not allowed/);
});

test("state remains unchanged after invalid event", () => {
  const transitions: Transitions = {
    idle: { start: "running" },
  };
  const machine = new StateMachine("idle", transitions);
  assert.throws(() => machine.send("stop"));
  assert.strictEqual(machine.getState(), "idle");
});

test("state machine chains multiple transitions", () => {
  const transitions: Transitions = {
    green: { next: "yellow" },
    yellow: { next: "red" },
    red: { next: "green" },
  };
  const machine = new StateMachine("green", transitions);
  machine.send("next");
  assert.strictEqual(machine.getState(), "yellow");
  machine.send("next");
  assert.strictEqual(machine.getState(), "red");
  machine.send("next");
  assert.strictEqual(machine.getState(), "green");
});
