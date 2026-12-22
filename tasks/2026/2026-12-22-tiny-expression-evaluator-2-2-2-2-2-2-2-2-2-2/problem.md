# Expression Evaluator

Build a function `evaluate(expr: str) -> float` that evaluates a simple arithmetic expression string. The expression may contain non-negative integers or decimals, the binary operators `+`, `-`, `*`, `/`, parentheses `(` `)`, and unary minus. Standard operator precedence applies (`*` and `/` before `+` and `-`), and parentheses override precedence. Whitespace should be ignored.

Edge cases to respect:
- Division by zero must raise `ZeroDivisionError`.
- Invalid characters, empty string, or malformed expressions (e.g., unbalanced parentheses, missing operands) must raise `ValueError`.
- Numbers can be integers or decimals; the result should always be a `float`.
