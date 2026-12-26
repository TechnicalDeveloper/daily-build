import test from "node:test";
import assert from "node:assert";
import { PriorityQueue } from "./solution";

test("empty queue reports empty and returns undefined", () => {
  const queue = new PriorityQueue<number>((a, b) => a - b);

  assert.strictEqual(queue.size(), 0);
  assert.strictEqual(queue.isEmpty(), true);
  assert.strictEqual(queue.peek(), undefined);
  assert.strictEqual(queue.pop(), undefined);
});

test("pop returns numbers in ascending order", () => {
  const queue = new PriorityQueue<number>((a, b) => a - b);
  const input = [5, 1, 4, 2, 3];

  for (const value of input) {
    queue.push(value);
  }

  const output: number[] = [];
  while (!queue.isEmpty()) {
    output.push(queue.pop() as number);
  }

  assert.deepStrictEqual(output, [1, 2, 3, 4, 5]);
});

test("custom comparator creates a descending priority queue", () => {
  const queue = new PriorityQueue<number>((a, b) => b - a);

  queue.push(7);
  queue.push(2);
  queue.push(9);
  queue.push(4);

  assert.strictEqual(queue.pop(), 9);
  assert.strictEqual(queue.pop(), 7);
  assert.strictEqual(queue.pop(), 4);
  assert.strictEqual(queue.pop(), 2);
  assert.strictEqual(queue.pop(), undefined);
});

test("peek returns the next item without removing it", () => {
  const queue = new PriorityQueue<string>((a, b) => a.localeCompare(b));

  queue.push("banana");
  queue.push("apple");
  queue.push("cherry");

  assert.strictEqual(queue.peek(), "apple");
  assert.strictEqual(queue.size(), 3);

  assert.strictEqual(queue.pop(), "apple");
  assert.strictEqual(queue.size(), 2);
  assert.strictEqual(queue.peek(), "banana");
});

test("interleaved pushes and pops keep the queue in priority order", () => {
  const queue = new PriorityQueue<number>((a, b) => a - b);

  queue.push(10);
  queue.push(5);
  queue.push(7);
  assert.strictEqual(queue.pop(), 5);

  queue.push(1);
  queue.push(3);
  assert.strictEqual(queue.peek(), 1);
  assert.strictEqual(queue.pop(), 1);
  assert.strictEqual(queue.pop(), 3);
  assert.strictEqual(queue.pop(), 7);
  assert.strictEqual(queue.pop(), 10);
  assert.strictEqual(queue.isEmpty(), true);
});
