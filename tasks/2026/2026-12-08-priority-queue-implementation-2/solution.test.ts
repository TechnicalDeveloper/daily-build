import test from "node:test";
import assert from "node:assert";
import { PriorityQueue } from "./solution";

test("min-heap basic operations", () => {
    const pq = new PriorityQueue<number>();
    pq.enqueue(3);
    pq.enqueue(1);
    pq.enqueue(2);
    assert.equal(pq.size(), 3);
    assert.equal(pq.peek(), 1);
    assert.equal(pq.dequeue(), 1);
    assert.equal(pq.dequeue(), 2);
    assert.equal(pq.dequeue(), 3);
    assert.equal(pq.dequeue(), undefined);
    assert.equal(pq.isEmpty(), true);
});

test("max-heap with custom comparator", () => {
    const pq = new PriorityQueue<number>((a, b) => b - a);
    pq.enqueue(3);
    pq.enqueue(1);
    pq.enqueue(2);
    assert.equal(pq.dequeue(), 3);
    assert.equal(pq.dequeue(), 2);
    assert.equal(pq.dequeue(), 1);
});

test("duplicate priorities", () => {
    const pq = new PriorityQueue<number>();
    pq.enqueue(5);
    pq.enqueue(5);
    pq.enqueue(5);
    assert.equal(pq.size(), 3);
    assert.equal(pq.dequeue(), 5);
    assert.equal(pq.dequeue(), 5);
    assert.equal(pq.dequeue(), 5);
    assert.equal(pq.dequeue(), undefined);
});

test("clear and isEmpty", () => {
    const pq = new PriorityQueue<string>();
    pq.enqueue("apple");
    pq.enqueue("banana");
    pq.clear();
    assert.equal(pq.isEmpty(), true);
    assert.equal(pq.size(), 0);
    assert.equal(pq.dequeue(), undefined);
    assert.equal(pq.peek(), undefined);
});

test("peek on empty returns undefined", () => {
    const pq = new PriorityQueue<number>();
    assert.equal(pq.peek(), undefined);
});
