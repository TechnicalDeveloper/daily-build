export function isMatch(pattern: string, path: string): boolean {
    // Collapse runs of two or more stars into a single ** token
    const normalizedPattern = pattern.replace(/\*{2,}/g, '**');
    const memo = new Map<string, boolean>();
    const pLen = normalizedPattern.length;
    const sLen = path.length;

    function dfs(pi: number, si: number): boolean {
        const key = `${pi}:${si}`;
        if (memo.has(key)) return memo.get(key)!;

        let result: boolean;

        if (pi === pLen) {
            result = si === sLen;
        } else {
            const pc = normalizedPattern[pi];

            if (pc === '*') {
                // Check for double star (**)
                if (pi + 1 < pLen && normalizedPattern[pi + 1] === '*') {
                    // ** token
                    // Branch A: skip the ** (and optionally the following slash if present)
                    if (pi + 2 < pLen && normalizedPattern[pi + 2] === '/') {
                        // **/ can match zero directories, so we can skip both ** and /
                        if (dfs(pi + 3, si)) {
                            result = true;
                        } else {
                            // Branch B: consume one character and stay on **
                            result = si < sLen && dfs(pi, si + 1);
                        }
                    } else {
                        // Plain ** not followed by slash
                        if (dfs(pi + 2, si)) {
                            result = true;
                        } else {
                            // Branch B: consume one character (including /)
                            result = si < sLen && dfs(pi, si + 1);
                        }
                    }
                } else {
                    // Single * : matches zero or more non-'/' characters
                    // Zero match
                    if (dfs(pi + 1, si)) {
                        result = true;
                    } else {
                        // One character, as long as it is not '/'
                        result = si < sLen && path[si] !== '/' && dfs(pi, si + 1);
                    }
                }
            } else if (pc === '?') {
                result = si < sLen && path[si] !== '/' && dfs(pi + 1, si + 1);
            } else {
                result = si < sLen && path[si] === pc && dfs(pi + 1, si + 1);
            }
        }

        memo.set(key, result);
        return result;
    }

    return dfs(0, 0);
}

export function matchPaths(pattern: string, paths: string[]): string[] {
    return paths.filter((p) => isMatch(pattern, p));
}
