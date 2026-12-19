import test from "node:test";
import assert from "node:assert";
import { diffLines } from "./solution";

test("empty arrays", () => {
  assert.deepStrictEqual(diffLines([], []), []);
});

test("no changes", () => {
  const lines = ["a", "b", "c"];
  assert.deepStrictEqual(diffLines(lines, lines), [" a", " b", " c"]);
});

test("insert and delete", () => {
  assert.deepStrictEqual(
    diffLines(["a", "b", "c"], ["a", "c", "d"]),
    [" a", "-b", " c", "+d"]
  );
});

test("completely different", () => {
  assert.deepStrictEqual(
    diffLines(["a", "b"], ["c", "d"]),
    ["-a", "-b", "+c", "+d"]
  );
});
