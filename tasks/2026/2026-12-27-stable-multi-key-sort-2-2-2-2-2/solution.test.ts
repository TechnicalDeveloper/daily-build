import test from 'node:test';
import assert from 'node:assert';
import { stableSortByKeys } from './solution';

interface Person {
  name: string;
  age: number;
  id: number;
}

const people: Person[] = [
  { name: 'Alice', age: 30, id: 1 },
  { name: 'Bob', age: 30, id: 2 },
  { name: 'Charlie', age: 25, id: 3 },
  { name: 'Diana', age: 35, id: 4 },
  { name: 'Eve', age: 30, id: 5 },
];

test('sorts by a single key in ascending order', () => {
  const result = stableSortByKeys(people, [{ selector: (p) => p.age }]);
  assert.deepStrictEqual(
    result.map((p) => p.id),
    [3, 1, 2, 5, 4],
  );
});

test('sorts by multiple keys with a descending secondary key', () => {
  const result = stableSortByKeys(people, [
    { selector: (p) => p.age },
    { selector: (p) => p.name, order: 'desc' },
  ]);
  assert.deepStrictEqual(result.map((p) => p.id), [3, 5, 2, 1, 4]);
});

test('is stable when all compared keys are equal', () => {
  const items = [
    { id: 1, group: 'a' },
    { id: 2, group: 'a' },
    { id: 3, group: 'a' },
  ];
  const result = stableSortByKeys(items, [{ selector: (x) => x.group }]);
  assert.deepStrictEqual(
    result.map((x) => x.id),
    [1, 2, 3],
  );
});

test('returns a copy in original order when no keys are supplied', () => {
  const items = [{ value: 2 }, { value: 1 }, { value: 3 }];
  const result = stableSortByKeys(items, []);
  assert.deepStrictEqual(result, items);
  assert.notStrictEqual(result, items);
});

test('handles an empty input array', () => {
  const empty: Array<{ value: number }> = [];
  assert.deepStrictEqual(
    stableSortByKeys(empty, [{ selector: (x) => x.value }]),
    [],
  );
});
