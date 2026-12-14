def similarity(s1: str, s2: str) -> float:
    if s1 == s2:
        return 1.0
    if not s1 or not s2:
        return 0.0

    def bigrams(s: str) -> set:
        if len(s) < 2:
            return {s}
        return {s[i:i+2] for i in range(len(s) - 1)}

    b1 = bigrams(s1)
    b2 = bigrams(s2)

    if not b1 or not b2:
        return 0.0

    intersection = len(b1 & b2)
    union = len(b1 | b2)
    return intersection / union
