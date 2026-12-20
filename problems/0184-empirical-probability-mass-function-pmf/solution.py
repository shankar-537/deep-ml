from collections import Counter


def empirical_pmf(samples):
    """
    Given an iterable of integer samples,
    return a list of (value, probability)
    pairs sorted by value ascending.
    """
    samples = list(samples)
    total = len(samples)
    if total == 0:
        return []

    counts = Counter(samples)
    return [(value, counts[value] / total) for value in sorted(counts)]