import test from "node:test";
import assert from "node:assert";
import { sortByKeys } from "./solution";

test("sorts by a single key", () => {
  const arr = [3, 1, 2];
  const sorted = sortByKeys(arr, [x => x]);
  assert.deepStrictEqual(sorted, [1, 2, 3]);
});

test("sorts by multiple keys (primary then secondary)", () => {
  const people = [
    { name: "Alice", age: 30 },
    { name: "Bob", age: 25 },
    { name: "Charlie", age: 25 },
    { name: "David", age: 35 },
  ];
  const sorted = sortByKeys(people, [p => p.age, p => p.name]);
  assert.deepStrictEqual(sorted, [
    { name: "Bob", age: 25 },
    { name: "Charlie", age: 25 },
    { name: "Alice", age: 30 },
    { name: "David", age: 35 },
  ]);
});

test("is stable for equal keys", () => {
  const arr = [
    { id: 1, group: "b" },
    { id: 2, group: "a" },
    { id: 3, group: "b" },
    { id: 4, group: "a" },
  ];
  const sorted = sortByKeys(arr, [x => x.group]);
  assert.deepStrictEqual(sorted, [
    { id: 2, group: "a" },
    { id: 4, group: "a" },
    { id: 1, group: "b" },
    { id: 3, group: "b" },
  ]);
});

test("handles empty array", () => {
  const sorted = sortByKeys<number>([], [x => x]);
  assert.deepStrictEqual(sorted, []);
});

test("handles single element array", () => {
  const sorted = sortByKeys([42], [x => x]);
  assert.deepStrictEqual(sorted, [42]);
});
