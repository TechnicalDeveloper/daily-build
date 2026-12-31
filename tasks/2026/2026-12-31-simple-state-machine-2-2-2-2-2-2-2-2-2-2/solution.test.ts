import test from "node:test";
import assert from "node:assert";
import { StateMachine } from "./solution";

test("initial state is correct", () => {
  const sm = new StateMachine("idle", {
    idle: { start: "running" },
    running: { pause: "paused", stop: "idle" },
    paused: { resume: "running", stop: "idle" },
  });
  assert.equal(sm.getCurrentState(), "idle");
});

test("transition moves to next state", () => {
  const sm = new StateMachine("idle", {
    idle: { start: "running" },
    running: { pause: "paused", stop: "idle" },
    paused: { resume: "running", stop: "idle" },
  });
  assert.equal(sm.transition("start"), "running");
  assert.equal(sm.getCurrentState(), "running");
  sm.transition("pause");
  assert.equal(sm.getCurrentState(), "paused");
});

test("invalid transition throws", () => {
  const sm = new StateMachine("idle", {
    idle: { start: "running" },
    running: { pause: "paused", stop: "idle" },
    paused: { resume: "running", stop: "idle" },
  });
  assert.throws(() => sm.transition("pause"), /Invalid transition/);
});

test("canTransition returns correct boolean", () => {
  const sm = new StateMachine("idle", {
    idle: { start: "running" },
    running: { pause: "paused", stop: "idle" },
    paused: { resume: "running", stop: "idle" },
  });
  assert.equal(sm.canTransition("start"), true);
  assert.equal(sm.canTransition("pause"), false);
});

test("reset returns to initial state", () => {
  const sm = new StateMachine("idle", {
    idle: { start: "running" },
    running: { pause: "paused", stop: "idle" },
    paused: { resume: "running", stop: "idle" },
  });
  sm.transition("start");
  sm.reset("idle");
  assert.equal(sm.getCurrentState(), "idle");
});
