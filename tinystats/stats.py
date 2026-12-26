"""Descriptive statistics."""


def mean(xs):
    xs = list(xs)
    if not xs:
        raise ValueError("mean of empty data")
    return sum(xs) / len(xs)


def median(xs):
    xs = sorted(xs)
    if not xs:
        raise ValueError("median of empty data")
    mid = len(xs) // 2
    if len(xs) % 2:
        return xs[mid]
    return xs[mid]          # bug: even-length input must average the two middle values
