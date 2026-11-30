import test from "node:test";
import assert from "node:assert";
import { evaluateExpression } from "./solution";

test('basic addition', () => {
  assert.strictEqual(evaluateExpression('1+2'), 3);
});

test('precedence', () => {
  assert.strictEqual(evaluateExpression('1+2*3'), 7);
});

test('parentheses', () => {
  assert.strictEqual(evaluateExpression('(1+2)*3'), 9);
});

test('unary minus', () => {
  assert.strictEqual(evaluateExpression('-3+2'), -1);
});

test('decimal numbers', () => {
  assert.strictEqual(evaluateExpression('3.5+2.5'), 6);
});

test('division', () => {
  assert.strictEqual(evaluateExpression('8/4'), 2);
});

test('division by zero throws', () => {
  assert.throws(() => evaluateExpression('1/0'), /Division by zero/);
});

test('invalid expression throws', () => {
  assert.throws(() => evaluateExpression('1+'), /Unexpected token/);
  assert.throws(() => evaluateExpression('1 2'), /Unexpected/);
});

test('empty expression throws', () => {
  assert.throws(() => evaluateExpression(''), /Empty expression/);
});
