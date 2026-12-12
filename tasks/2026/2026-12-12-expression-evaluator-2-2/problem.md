# Tiny Expression Evaluator

Implement a function `evaluate(expression: str) -> float` that evaluates a simple arithmetic expression. The expression may contain integers, the operators `+`, `-`, `*`, `/`, and parentheses `(` and `)`. It should handle standard operator precedence (`*` and `/` before `+` and `-`), parentheses for grouping, and unary minus (e.g., `-3` or `-(2+3)`). Whitespace may appear anywhere and should be ignored. The function must return a float result.

Edge cases to respect:
- Division by zero must raise a `ValueError` with the message `"division by zero"`.
- Invalid syntax (e.g., unmatched parentheses, misplaced operators, unknown characters) must raise a `ValueError` with the message `"invalid expression"`.
- An empty or whitespace-only expression must raise `ValueError` with `"invalid expression"`.
