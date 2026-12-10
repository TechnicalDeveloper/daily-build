export function mergeIntervals(intervals: [number, number][]): [number, number][] {
    if (intervals.length === 0) return [];
    const sorted = [...intervals].sort((a, b) => a[0] - b[0]);
    const result: [number, number][] = [sorted[0]];
    for (let i = 1; i < sorted.length; i++) {
        const [start, end] = sorted[i];
        const last = result[result.length - 1];
        if (start <= last[1]) {
            if (end > last[1]) {
                last[1] = end;
            }
        } else {
            result.push([start, end]);
        }
    }
    return result;
}
