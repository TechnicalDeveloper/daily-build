import test from "node:test";
import assert from "node:assert";
import { evaluate } from "./solution";

test("simple addition", () => {
    assert.strictEqual(evaluate("1+2"), 3);
});

test("operator precedence", () => {
    assert.strictEqual(evaluate("2+3*4"), 14);
});

test("parentheses override precedence", () => {
    assert.strictEqual(evaluate("(2+3)*4"), 20);
});

test("unary minus", () => {
    assert.strictEqual(evaluate("-5+3"), -2);
});

test("decimal numbers and division", () => {
    assert.strictEqual(evaluate("10/4"), 2.5);
});

test("division by zero throws", () => {
    assert.throws(() => evaluate("1/0"));
});

test("invalid expression throws", () => {
    assert.throws(() => evaluate("1+*2"));
});

test("unbalanced parentheses throws", () => {
    assert.throws(() => evaluate("(1+2"));
});
