import test from "node:test";
import assert from "node:assert";
import { stableSortByKeys } from "./solution";

interface Person {
  name: string;
  age: number;
  score: number;
}

test("sorts by a single numeric key", () => {
  const people: Person[] = [
    { name: "Alice", age: 30, score: 90 },
    { name: "Bob", age: 25, score: 80 },
    { name: "Charlie", age: 35, score: 85 },
  ];
  const sorted = stableSortByKeys(people, [(p) => p.age]);
  assert.deepStrictEqual(sorted, [
    { name: "Bob", age: 25, score: 80 },
    { name: "Alice", age: 30, score: 90 },
    { name: "Charlie", age: 35, score: 85 },
  ]);
});

test("sorts by multiple keys (primary, then secondary)", () => {
  const items = [
    { group: "B", value: 2 },
    { group: "A", value: 3 },
    { group: "B", value: 1 },
    { group: "A", value: 2 },
  ];
  const sorted = stableSortByKeys(items, [(i) => i.group, (i) => i.value]);
  assert.deepStrictEqual(sorted, [
    { group: "A", value: 2 },
    { group: "A", value: 3 },
    { group: "B", value: 1 },
    { group: "B", value: 2 },
  ]);
});

test("is stable when all keys are equal", () => {
  const items = [
    { id: 1, key: "same" },
    { id: 2, key: "same" },
    { id: 3, key: "same" },
  ];
  const sorted = stableSortByKeys(items, [(i) => i.key]);
  assert.deepStrictEqual(sorted, items); // order unchanged
});

test("handles empty array and empty keys array", () => {
  const empty = stableSortByKeys([], [(x: number) => x]);
  assert.deepStrictEqual(empty, []);

  const original = [3, 1, 2];
  const noKeys = stableSortByKeys(original, []);
  assert.deepStrictEqual(noKeys, original); // stable, no reordering
});
