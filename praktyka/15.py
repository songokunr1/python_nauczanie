"""
Task 15: Detect overlapping intervals.

You get a list of time intervals as tuples of ints: (start, end), start <= end.
Intervals are half-open: [start, end) — so (1, 2) and (2, 3) do NOT overlap.

Write a function `has_overlap(intervals)` returning True if ANY two intervals
overlap, False otherwise.

Rules:
  - an interval with start == end (zero length) never overlaps anything
  - fewer than 2 intervals -> False
  - do not modify the input list

Example:
    has_overlap([(1, 5), (4, 8)]) -> True
    has_overlap([(1, 2), (2, 3)]) -> False
"""


# --- Your solution ---
def has_overlap(intervals):
    """True if any two half-open intervals overlap."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: simple overlap
    assert has_overlap([(1, 5), (4, 8)]) is True, "FAIL test1"

    # Test 2: touching edges do NOT overlap (half-open)
    assert has_overlap([(1, 2), (2, 3)]) is False, "FAIL test2"

    # Test 3: unsorted input still detected
    assert has_overlap([(10, 20), (1, 5), (4, 11)]) is True, "FAIL test3"

    # Test 4: zero-length interval never overlaps
    assert has_overlap([(1, 5), (3, 3)]) is False, f"FAIL test4: {has_overlap([(1, 5), (3, 3)])}"

    # Test 5: many disjoint
    assert has_overlap([(0, 1), (2, 3), (4, 5), (6, 7)]) is False, "FAIL test5"

    # Test 6: fewer than 2 intervals
    assert has_overlap([]) is False, "FAIL test6a"
    assert has_overlap([(1, 2)]) is False, "FAIL test6b"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
