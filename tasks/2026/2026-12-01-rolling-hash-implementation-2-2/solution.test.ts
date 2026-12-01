import test from "node:test";
import assert from "node:assert";
import { RollingHash } from "./solution";

test("RollingHash: basic hash matches naive for a simple string", () => {
  const s = "hello";
  const rh = new RollingHash(s);
  // Compare with a direct naive calculation
  const naive = (start: number, len: number): number => {
    let h = 0n;
    for (let i = 0; i < len; i++) {
      h = (h * 131n + BigInt(s.charCodeAt(start + i))) % 1000000007n;
    }
    return Number(h);
  };

  assert.strictEqual(rh.hash(0, 5), naive(0, 5));
  assert.strictEqual(rh.hash(1, 3), naive(1, 3));
  assert.strictEqual(rh.hash(4, 1), naive(4, 1));
});

test("RollingHash: length 0 returns 0", () => {
  const rh = new RollingHash("abc");
  assert.strictEqual(rh.hash(0, 0), 0);
  assert.strictEqual(rh.hash(2, 0), 0);
  const empty = new RollingHash("");
  assert.strictEqual(empty.hash(0, 0), 0);
});

test("RollingHash: throws on invalid ranges", () => {
  const rh = new RollingHash("abc");
  assert.throws(() => rh.hash(-1, 1));
  assert.throws(() => rh.hash(1, 3));
  assert.throws(() => rh.hash(2, 2));
  assert.throws(() => rh.hash(0, 4));
});

test("RollingHash: random substrings match naive hash", () => {
  const alphabet = "abcdefghijklmnopqrstuvwxyz0123456789";
  const s = Array.from({ length: 100 }, () => alphabet[Math.floor(Math.random() * alphabet.length)]).join("");
  const rh = new RollingHash(s);
  const naive = (start: number, len: number): number => {
    let h = 0n;
    for (let i = 0; i < len; i++) {
      h = (h * 131n + BigInt(s.charCodeAt(start + i))) % 1000000007n;
    }
    return Number(h);
  };

  // Test a few random positions and lengths
  for (let t = 0; t < 50; t++) {
    const start = Math.floor(Math.random() * s.length);
    const len = Math.floor(Math.random() * (s.length - start + 1));
    assert.strictEqual(rh.hash(start, len), naive(start, len));
  }
});
