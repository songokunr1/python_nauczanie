"""
Task solution 18: Percentyl z interpolacja liniowa.
"""

import math


def percentile(values, p):
    """Percentyl methoda interpolacji liniowej (jak numpy default)."""
    if not values:
        raise ValueError("values must not be empty")
    if not 0 <= p <= 100:
        raise ValueError("p must be in [0, 100]")
    s = sorted(values)
    i = (len(s) - 1) * p / 100
    lo = math.floor(i)
    hi = math.ceil(i)
    if lo == hi:
        return s[lo]
    return s[lo] + (i - lo) * (s[hi] - s[lo])


# --- TESTS ---
def run_tests():
    assert percentile([4, 1, 3, 2], 50) == 2.5, "FAIL test1"
    assert percentile([1, 2, 3, 4], 0) == 1, "FAIL test2a"
    assert percentile([1, 2, 3, 4], 100) == 4, "FAIL test2b"
    assert percentile([1, 2, 3, 4], 75) == 3.25, "FAIL test3"
    assert percentile([7], 42) == 7, "FAIL test4"

    data = [3, 1, 2]
    percentile(data, 50)
    assert data == [3, 1, 2], "FAIL test5"

    for args in ([[1, 2], -1], [[1, 2], 101], [[], 50]):
        try:
            percentile(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"FAIL test6: {args} should raise ValueError")

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
