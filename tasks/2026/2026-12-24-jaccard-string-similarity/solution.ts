export function similarity(a: string, b: string): number {
    const normA = a.toLowerCase();
    const normB = b.toLowerCase();
    const bigramsA = getBigrams(normA);
    const bigramsB = getBigrams(normB);
    if (bigramsA.size === 0 && bigramsB.size === 0) {
        return normA === normB ? 1 : 0;
    }
    const intersection = new Set([...bigramsA].filter(x => bigramsB.has(x)));
    const union = new Set([...bigramsA, ...bigramsB]);
    return intersection.size / union.size;
}

function getBigrams(s: string): Set<string> {
    const bigrams = new Set<string>();
    for (let i = 0; i < s.length - 1; i++) {
        bigrams.add(s.substring(i, i + 2));
    }
    return bigrams;
}
