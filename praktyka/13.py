"""
Task 13: Moving average (sliding window).

Write a function `moving_avg(values, window)` that returns a list of moving
averages with the given window size.

Rules:
  - output has len(values) - window + 1 elements (empty list if not enough data)
  - each element is the arithmetic mean of `window` consecutive values
  - `window` must be >= 1; raise ValueError if window < 1
  - floats in the output may be compared with == (tests use exact values)

Example:
    moving_avg([1, 2, 3, 4], 2) -> [1.5, 2.5, 3.5]
    moving_avg([1, 2, 3], 3) -> [2.0]
"""


# --- Your solution ---
def moving_avg(values, window):
    """Return moving averages of `values` with window `window`."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: basic
    assert moving_avg([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5], "FAIL test1"

    # Test 2: whole list as window
    assert moving_avg([1, 2, 3], 3) == [2.0], "FAIL test2"

    # Test 3: window 1 -> same values as floats
    assert moving_avg([5, 6], 1) == [5.0, 6.0], "FAIL test3"

    # Test 4: not enough data
    assert moving_avg([1, 2], 5) == [], "FAIL test4"

    # Test 5: empty input
    assert moving_avg([], 2) == [], "FAIL test5"

    # Test 6: invalid window
    try:
        moving_avg([1, 2], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("FAIL test6: window=0 should raise ValueError")

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
