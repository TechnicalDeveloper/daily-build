# Tiny Expression Evaluator

Build a function `evaluate(expression: string): number` that evaluates a simple arithmetic expression. Supported operators are `+`, `-`, `*`, `/`, parentheses `(` and `)`, and unary minus. Numbers may be integers or decimals. Whitespace is ignored.

Edge cases to respect:
- Division by zero must throw an `Error`.
- Unbalanced parentheses or invalid syntax must throw an `Error`.
- Empty or whitespace-only expressions must throw an `Error`.

Example usage:
```ts
evaluate("1 + 2")        // 3
evaluate("2 + 3 * 4")    // 14
evaluate("(2 + 3) * 4")  // 20
evaluate("-5 + 3")       // -2
```
