import test from "node:test";
import assert from "node:assert";
import { debounce } from "./solution";

const wait = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

test("debounces trailing calls", async () => {
  let count = 0;
  const fn = debounce(() => { count++; }, 20);

  fn();
  fn();
  fn();

  assert.strictEqual(count, 0);
  await wait(30);
  assert.strictEqual(count, 1);
});

test("fires immediately when immediate = true", async () => {
  let count = 0;
  const fn = debounce(() => { count++; }, 20, true);

  fn();
  assert.strictEqual(count, 1);

  fn();
  fn();
  assert.strictEqual(count, 1); // still called only once within wait

  await wait(25);
  fn();
  assert.strictEqual(count, 2);
});

test("cancel prevents pending invocation", async () => {
  let count = 0;
  const fn = debounce(() => { count++; }, 30);

  fn();
  fn.cancel();
  await wait(40);
  assert.strictEqual(count, 0);
});

test("flush invokes pending call immediately", () => {
  let count = 0;
  const fn = debounce(() => { count++; }, 50);

  fn();
  fn.flush();
  assert.strictEqual(count, 1);
});

test("flush does nothing when no call is pending", () => {
  let count = 0;
  const fn = debounce(() => { count++; }, 10);
  fn.flush();
  assert.strictEqual(count, 0);
});
