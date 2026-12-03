"""
Task solution 13: Srednia kroczaca (sliding window).
"""


def moving_avg(values, window):
    """Srednie kroczace z oknem `window`."""
    if window < 1:
        raise ValueError("window must be >= 1")
    out = []
    total = 0
    for i, v in enumerate(values):
        total += v
        if i >= window:
            total -= values[i - window]
        if i >= window - 1:
            out.append(total / window)
    return out


# --- TESTS ---
def run_tests():
    assert moving_avg([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5], "FAIL test1"
    assert moving_avg([1, 2, 3], 3) == [2.0], "FAIL test2"
    assert moving_avg([5, 6], 1) == [5.0, 6.0], "FAIL test3"
    assert moving_avg([1, 2], 5) == [], "FAIL test4"
    assert moving_avg([], 2) == [], "FAIL test5"

    try:
        moving_avg([1, 2], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("FAIL test6: window=0 should raise ValueError")

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
