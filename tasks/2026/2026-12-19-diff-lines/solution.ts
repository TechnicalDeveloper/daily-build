export function diffLines(oldLines: string[], newLines: string[]): string[] {
  const n = oldLines.length;
  const m = newLines.length;

  // dp[i][j] = length of LCS of oldLines[i:] and newLines[j:]
  const dp: number[][] = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--) {
    for (let j = m - 1; j >= 0; j--) {
      if (oldLines[i] === newLines[j]) {
        dp[i][j] = dp[i + 1][j + 1] + 1;
      } else {
        dp[i][j] = Math.max(dp[i + 1][j], dp[i][j + 1]);
      }
    }
  }

  const result: string[] = [];
  let i = 0;
  let j = 0;

  while (i < n && j < m) {
    if (oldLines[i] === newLines[j]) {
      result.push(" " + oldLines[i]);
      i++;
      j++;
    } else if (dp[i + 1][j] >= dp[i][j + 1]) {
      result.push("-" + oldLines[i]);
      i++;
    } else {
      result.push("+" + newLines[j]);
      j++;
    }
  }

  while (i < n) {
    result.push("-" + oldLines[i]);
    i++;
  }

  while (j < m) {
    result.push("+" + newLines[j]);
    j++;
  }

  return result;
}
