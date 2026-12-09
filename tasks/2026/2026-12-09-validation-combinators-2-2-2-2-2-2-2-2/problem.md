# Validation Combinators

Build a small validation combinator library. A validator is a function that takes a value and returns a list of error messages (empty list means valid). Implement the following combinators:

- `is_type(expected_type)`: returns a validator that checks `type(value) is expected_type`. Error message: `"expected {type_name}, got {actual_type_name}"`.
- `one_of(*allowed)`: returns a validator that checks `value in allowed`. Error message: `"must be one of {allowed}"`.
- `optional(validator)`: returns a validator that passes if `value is None`, otherwise delegates to `validator`.
- `list_of(item_validator)`: returns a validator that checks `value` is a list and applies `item_validator` to each element. Errors are prefixed with `"item {index}: "`. If value is not a list, return `["expected a list"]`.
- `all_of(*validators)`: returns a validator that concatenates errors from all given validators.
- `any_of(*validators)`: returns a validator that succeeds if at least one validator succeeds; if none succeed, concatenates all errors from all validators.

Edge cases to respect:
- An empty list should be valid for `list_of`.
- `optional(None)` should be valid.
- `any_of` should stop checking as soon as one validator passes.
- Type checking uses exact type, not subclass (use `type(value) is expected_type`).
