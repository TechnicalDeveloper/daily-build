# Humanize Seconds

Implement a function `humanize_seconds(seconds: int) -> str` that converts a non-negative number of seconds into a human-readable string using days, hours, minutes, and seconds.

The output should follow these rules:
- Use singular for 1 unit (e.g., "1 second", "1 hour") and plural otherwise.
- Join multiple units with commas and a space (e.g., "1 day, 2 hours").
- For zero seconds, return "0 seconds".
- Raise `ValueError` for negative input.

Edge cases to respect:
- Zero seconds.
- Exactly one of a unit (e.g., 3600 -> "1 hour").
- Combination of units (e.g., 90061 -> "1 day, 1 hour, 1 minute, 1 second").
