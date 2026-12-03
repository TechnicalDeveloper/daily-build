import test from "node:test";
import assert from "node:assert";
import { withRetry } from "./solution";

test("succeeds immediately when no error", async () => {
  let calls = 0;
  const result = await withRetry(async () => {
    calls++;
    return "ok";
  }, { retries: 3 });
  assert.strictEqual(result, "ok");
  assert.strictEqual(calls, 1);
});

test("retries until success", async () => {
  let calls = 0;
  const result = await withRetry(async () => {
    calls++;
    if (calls < 3) throw new Error("fail");
    return "success";
  }, { retries: 3, baseDelay: 0 });
  assert.strictEqual(result, "success");
  assert.strictEqual(calls, 3);
});

test("throws after retries exhausted", async () => {
  let calls = 0;
  await assert.rejects(
    withRetry(async () => {
      calls++;
      throw new Error("always fail");
    }, { retries: 2, baseDelay: 0 }),
    /always fail/
  );
  assert.strictEqual(calls, 3); // initial + 2 retries
});

test("does not retry when shouldRetry returns false", async () => {
  let calls = 0;
  await assert.rejects(
    withRetry(async () => {
      calls++;
      throw new Error("no retry");
    }, {
      retries: 5,
      baseDelay: 0,
      shouldRetry: () => false,
    }),
    /no retry/
  );
  assert.strictEqual(calls, 1);
});

test("retries only if error matches predicate", async () => {
  let calls = 0;
  const error = new Error("should retry");
  const noRetry = new Error("no retry");
  const result = await withRetry(async () => {
    calls++;
    if (calls < 3) {
      throw error;
    }
    return "done";
  }, {
    retries: 5,
    baseDelay: 0,
    shouldRetry: (e) => e === error,
  });
  assert.strictEqual(result, "done");
  assert.strictEqual(calls, 3);
});
