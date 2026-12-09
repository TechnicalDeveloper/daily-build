def _bigrams(text):
    return {text[i:i + 2] for i in range(len(text) - 1)}


def similarity(a, b):
    if not isinstance(a, str) or not isinstance(b, str):
        raise TypeError('similarity() expects two strings')

    if a == b:
        return 1.0

    bigrams_a = _bigrams(a)
    bigrams_b = _bigrams(b)

    if not bigrams_a and not bigrams_b:
        return 0.0

    overlap = len(bigrams_a & bigrams_b)
    return (2.0 * overlap) / (len(bigrams_a) + len(bigrams_b))
