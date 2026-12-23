import test from "node:test";
import assert from "node:assert";
import { formatDuration } from "./solution";

test("formats zero seconds", () => {
  assert.strictEqual(formatDuration(0), "0s");
});

test("formats combined units", () => {
  assert.strictEqual(formatDuration(3661), "1h 1m 1s");
});

test("formats days, hours, minutes, seconds", () => {
  assert.strictEqual(formatDuration(90061), "1d 1h 1m 1s");
});

test("formats years", () => {
  assert.strictEqual(formatDuration(31536000), "1y");
});

test("throws on negative seconds", () => {
  assert.throws(() => formatDuration(-1), /non-negative/);
});
