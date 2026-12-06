import test from "node:test";
import assert from "node:assert";
import { retryWithBackoff } from "./solution";

test("retries after failure and succeeds", async () => {
  let calls = 0;
  const fn = async () => {
    calls++;
    if (calls < 3) throw new Error("fail");
    return "success";
  };
  const result = await retryWithBackoff(fn, { retries: 3, baseDelayMs: 0, jitter: false });
  assert.equal(result, "success");
  assert.equal(calls, 3);
});

test("throws after retries exhausted", async () => {
  let calls = 0;
  const fn = async () => {
    calls++;
    throw new Error("always fail");
  };
  await assert.rejects(retryWithBackoff(fn, { retries: 2, baseDelayMs: 0 }), /always fail/);
  assert.equal(calls, 3);
});

test("does not retry when retries is 0", async () => {
  let calls = 0;
  const fn = async () => {
    calls++;
    throw new Error("fail");
  };
  await assert.rejects(retryWithBackoff(fn, { retries: 0, baseDelayMs: 0 }), /fail/);
  assert.equal(calls, 1);
});

test("handles non-Error rejection and respects maxDelayMs", async () => {
  let calls = 0;
  const fn = async () => {
    calls++;
    if (calls < 3) {
      throw "string error";
    }
    return 42;
  };
  const result = await retryWithBackoff(fn, { retries: 5, baseDelayMs: 1, maxDelayMs: 10, jitter: false });
  assert.equal(result, 42);
  assert.equal(calls, 3);
});
