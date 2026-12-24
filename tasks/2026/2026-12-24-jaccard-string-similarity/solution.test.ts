import test from "node:test";
import assert from "node:assert";
import { similarity } from "./solution";

test("identical strings return 1", () => {
    assert.strictEqual(similarity("hello", "hello"), 1);
});

test("completely different strings return 0", () => {
    assert.strictEqual(similarity("abc", "xyz"), 0);
});

test("empty strings are handled", () => {
    assert.strictEqual(similarity("", ""), 1);
    assert.strictEqual(similarity("", "abc"), 0);
});

test("single character strings work", () => {
    assert.strictEqual(similarity("a", "a"), 1);
    assert.strictEqual(similarity("a", "b"), 0);
});

test("case-insensitive comparison", () => {
    assert.strictEqual(similarity("Hello", "hello"), 1);
});

test("partial overlap returns a value between 0 and 1", () => {
    const score = similarity("night", "nacht");
    assert.ok(score > 0 && score < 1);
});
