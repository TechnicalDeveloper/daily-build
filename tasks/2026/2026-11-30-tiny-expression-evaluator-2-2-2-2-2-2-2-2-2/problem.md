# Tiny Expression Evaluator

# Tiny Expression Evaluator

Build a function that evaluates a simple arithmetic expression.

## Requirements
- `export function evaluateExpression(expr: string): number`
- Supports numbers (integer and decimal), operators `+`, `-`, `*`, `/`, and parentheses.
- Standard operator precedence: `*` and `/` bind tighter than `+` and `-`.
- Unary minus is supported.
- Throws an `Error` with message `"Division by zero"` when dividing by zero.
- Throws an `Error` when the expression is empty, has invalid syntax, or contains trailing tokens.

## Edge Cases to Respect
1. `evaluateExpression('1/0')` must throw `Error` with message `"Division by zero"`.
2. `evaluateExpression('')` must throw an `Error` (any message).
3. `evaluateExpression('1+2*3')` must return `7` (precedence).
4. `evaluateExpression('-(3+2)')` must return `-5` (unary minus with parentheses).
