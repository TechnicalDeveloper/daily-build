def levenshtein_similarity(a: str, b: str) -> float:
    if a == b:
        return 1.0

    len_a, len_b = len(a), len(b)
    if len_a == 0 or len_b == 0:
        return 0.0

    if len_a < len_b:
        a, b = b, a
        len_a, len_b = len_b, len_a

    previous = list(range(len_b + 1))
    for i, ch_a in enumerate(a, 1):
        current = [i]
        for j, ch_b in enumerate(b, 1):
            insertion = current[j - 1] + 1
            deletion = previous[j] + 1
            substitution = previous[j - 1] + (ch_a != ch_b)
            current.append(min(insertion, deletion, substitution))
        previous = current

    distance = previous[len_b]
    return 1.0 - (distance / len_a)
