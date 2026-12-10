# Human Readable Duration Formatter

Write a function `format_duration(seconds: int) -> str`.

Given a non-negative integer number of seconds, return a human-readable duration string.

Rules:
- Years are 365 days; days are 24 hours; hours are 60 minutes; minutes are 60 seconds.
- If the duration is 0, return `"now"`.
- If the duration is negative, raise `ValueError`.
- Only include non-zero units.
- Join parts with `", "` between all but the last two, and `" and "` between the last two.
- Pluralize unit names with `"s"` when the value is not 1.

Examples:
- `format_duration(0)` -> `"now"`
- `format_duration(62)` -> `"1 minute and 2 seconds"`
- `format_duration(3661)` -> `"1 hour, 1 minute and 1 second"`
- `format_duration(31622400)` -> `"1 year and 1 day"`
