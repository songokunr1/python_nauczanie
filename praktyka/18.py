"""
Task 18: Compute percentiles.

Write a function `percentile(values, p)` that returns the p-th percentile of
a non-empty list of numbers, using LINEAR INTERPOLATION between closest ranks
(the same method as numpy's default).

Method:
  - sort the values
  - virtual index i = (n - 1) * p / 100
  - result = values[floor(i)] + (i - floor(i)) * (values[ceil(i)] - values[floor(i)])

Rules:
  - p must be between 0 and 100 inclusive; raise ValueError otherwise
  - empty values -> raise ValueError
  - do not modify the input list

Example:
    percentile([1, 2, 3, 4], 50) -> 2.5
    percentile([1, 2, 3, 4], 0)  -> 1
    percentile([1, 2, 3, 4], 100) -> 4
"""


# --- Your solution ---
def percentile(values, p):
    """Return the p-th percentile with linear interpolation."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: median of even list
    assert percentile([4, 1, 3, 2], 50) == 2.5, "FAIL test1"

    # Test 2: edges
    assert percentile([1, 2, 3, 4], 0) == 1, "FAIL test2a"
    assert percentile([1, 2, 3, 4], 100) == 4, "FAIL test2b"

    # Test 3: interpolation (75th of [1,2,3,4] -> between 3 and 4 at 0.25)
    assert percentile([1, 2, 3, 4], 75) == 3.25, f"FAIL test3: {percentile([1, 2, 3, 4], 75)}"

    # Test 4: single value
    assert percentile([7], 42) == 7, "FAIL test4"

    # Test 5: input not modified
    data = [3, 1, 2]
    percentile(data, 50)
    assert data == [3, 1, 2], "FAIL test5"

    # Test 6: invalid args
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
