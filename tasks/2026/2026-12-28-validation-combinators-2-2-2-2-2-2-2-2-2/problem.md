# Validation Combinators in Python

Build a set of validation combinators. A validator is a function that takes a value and returns a tuple `(value, errors)`, where `value` is the validated (possibly transformed) value and `errors` is a list of error messages (empty if valid). Implement the following combinators:

- `success(value)` – returns a validator that always succeeds with the given value.
- `failure(error)` – returns a validator that always fails with the given error message.
- `all_of(*validators)` – runs each validator in order; short-circuits on the first error and returns that error (does not collect all errors).
- `any_of(*validators)` – tries each validator; returns the first successful result; if all fail, returns a list of all errors.
- `optional(validator)` – if input is `None`, returns success without running the inner validator; otherwise runs the inner validator.
- `map(validator, func)` – applies `func` to the validated value on success.
- `bind(validator, func)` – chains validators: `func` takes the validated value and returns a new validator, which is then run on that value.

Also provide two primitive validators:
- `is_type(t)` – checks that the value is an instance of type `t`.
- `min_length(n)` – checks that the value has length at least `n`.

Edge cases to respect:
- `all_of` must stop at the first failure (short-circuit) and return only that error.
- `any_of` must return the first successful result, ignoring later errors.
- `optional` must not run the inner validator when the value is `None`.
- `min_length` must fail gracefully rather than raising an exception when the value does not support `len`.
