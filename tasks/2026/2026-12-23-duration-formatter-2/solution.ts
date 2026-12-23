export function formatDuration(seconds: number): string {
  if (seconds < 0) {
    throw new Error("seconds must be non-negative");
  }
  if (!Number.isInteger(seconds)) {
    throw new Error("seconds must be an integer");
  }

  const years = Math.floor(seconds / (365 * 24 * 60 * 60));
  seconds -= years * 365 * 24 * 60 * 60;
  const days = Math.floor(seconds / (24 * 60 * 60));
  seconds -= days * 24 * 60 * 60;
  const hours = Math.floor(seconds / (60 * 60));
  seconds -= hours * 60 * 60;
  const minutes = Math.floor(seconds / 60);
  seconds -= minutes * 60;
  const secs = seconds;

  const parts: string[] = [];
  if (years > 0) parts.push(`${years}y`);
  if (days > 0) parts.push(`${days}d`);
  if (hours > 0) parts.push(`${hours}h`);
  if (minutes > 0) parts.push(`${minutes}m`);
  if (secs > 0) parts.push(`${secs}s`);

  if (parts.length === 0) {
    return "0s";
  }
  return parts.join(" ");
}
