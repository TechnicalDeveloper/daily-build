import test from "node:test";
import assert from "node:assert";
import { debounce } from "./solution";

test("debounce delays invocation until after wait", async () => {
  let calls = 0;
  const fn = debounce((x: number) => { calls += x; }, 30);
  fn(1);
  fn(2);
  fn(3);
  assert.strictEqual(calls, 0); // not called yet
  await new Promise((resolve) => setTimeout(resolve, 50));
  assert.strictEqual(calls, 3); // only the last call's argument is used
});

test("debounce with leading invokes immediately", async () => {
  let calls: number[] = [];
  const fn = debounce((x: number) => { calls.push(x); }, 30, { leading: true });
  fn(1);
  fn(2);
  fn(3);
  assert.deepStrictEqual(calls, [1]); // first call invoked immediately
  await new Promise((resolve) => setTimeout(resolve, 50));
  assert.deepStrictEqual(calls, [1, 3]); // trailing call with last arg
});

test("debounce preserves `this` context", async () => {
  const obj = {
    value: 42,
    method: function(this: { value: number }, x: number) {
      return this.value + x;
    }
  };
  let result = 0;
  const fn = debounce(function(this: { value: number }, x: number) {
    result = this.value + x;
  }, 20);
  fn.call(obj, 10);
  await new Promise((resolve) => setTimeout(resolve, 40));
  assert.strictEqual(result, 52);
});

test("debounce only triggers once for rapid calls", async () => {
  let count = 0;
  const fn = debounce(() => { count++; }, 20);
  for (let i = 0; i < 10; i++) {
    fn();
  }
  assert.strictEqual(count, 0);
  await new Promise((resolve) => setTimeout(resolve, 40));
  assert.strictEqual(count, 1);
});

test("debounce with leading and trailing false", async () => {
  let calls: number[] = [];
  const fn = debounce((x: number) => { calls.push(x); }, 20, { leading: true, trailing: false });
  fn(1);
  fn(2);
  fn(3);
  assert.deepStrictEqual(calls, [1]); // only leading call
  await new Promise((resolve) => setTimeout(resolve, 40));
  assert.deepStrictEqual(calls, [1]); // no trailing call
});
