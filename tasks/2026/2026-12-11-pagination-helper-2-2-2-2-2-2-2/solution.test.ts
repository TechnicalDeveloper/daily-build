import test from "node:test";
import assert from "node:assert";
import { paginate } from "./solution";

test("paginates first page", () => {
  const items = [1, 2, 3, 4, 5];
  const result = paginate(items, 1, 2);
  assert.deepEqual(result.data, [1, 2]);
  assert.equal(result.total, 5);
  assert.equal(result.totalPages, 3);
  assert.equal(result.page, 1);
  assert.equal(result.pageSize, 2);
  assert.equal(result.hasNext, true);
  assert.equal(result.hasPrev, false);
});

test("paginates negative page clamps to 1", () => {
  const items = [1, 2, 3];
  const result = paginate(items, -1, 2);
  assert.equal(result.page, 1);
  assert.deepEqual(result.data, [1, 2]);
});

test("page beyond total returns empty data and no next", () => {
  const items = [1, 2, 3];
  const result = paginate(items, 10, 2);
  assert.deepEqual(result.data, []);
  assert.equal(result.totalPages, 2);
  assert.equal(result.hasNext, false);
  assert.equal(result.hasPrev, true);
  assert.equal(result.page, 10);
});

test("empty array gives totalPages 0 and no next/prev", () => {
  const result = paginate([], 1, 5);
  assert.deepEqual(result.data, []);
  assert.equal(result.total, 0);
  assert.equal(result.totalPages, 0);
  assert.equal(result.hasNext, false);
  assert.equal(result.hasPrev, false);
});

test("pageSize larger than items returns all and hasNext false", () => {
  const items = [1, 2, 3];
  const result = paginate(items, 1, 10);
  assert.deepEqual(result.data, [1, 2, 3]);
  assert.equal(result.totalPages, 1);
  assert.equal(result.hasNext, false);
  assert.equal(result.hasPrev, false);
});

test("non-integer page and pageSize are floored", () => {
  const items = [1, 2, 3, 4, 5];
  const result = paginate(items, 1.9, 2.7);
  assert.equal(result.page, 1);
  assert.equal(result.pageSize, 2);
  assert.deepEqual(result.data, [1, 2]);
});
