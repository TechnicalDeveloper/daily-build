# Duration Formatter

Implement a function `formatDuration(seconds: number): string` that converts a non-negative integer number of seconds into a human-readable string using the most appropriate units (years, days, hours, minutes, seconds). The output should be in the format "Xy Xd Xh Xm Xs" where each part is omitted if zero, except for the smallest non-zero unit which should always be included. For zero seconds, return "0s". For example, 3661 -> "1h 1m 1s", 90061 -> "1d 1h 1m 1s", 31536000 -> "1y". Edge cases: negative input throws Error, non-integer input throws Error, zero returns "0s".
