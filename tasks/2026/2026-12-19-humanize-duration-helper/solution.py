def humanize_seconds(seconds: int) -> str:
    if seconds < 0:
        raise ValueError("seconds must be non-negative")
    if seconds == 0:
        return "0 seconds"
    units = [("day", 86400), ("hour", 3600), ("minute", 60), ("second", 1)]
    parts = []
    for unit_name, unit_sec in units:
        if seconds >= unit_sec:
            count = seconds // unit_sec
            seconds %= unit_sec
            if count == 1:
                parts.append(f"{count} {unit_name}")
            else:
                parts.append(f"{count} {unit_name}s")
    return ", ".join(parts)
