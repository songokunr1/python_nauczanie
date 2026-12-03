"""
Task 10: Chunk a list into batches.

Write a function `chunkify(items, size)` that splits a list into batches
of at most `size` elements, preserving order.

Rules:
  - the last batch may be smaller than `size`
  - empty input -> empty list of batches
  - `size` must be a positive int; raise ValueError otherwise

Example:
    chunkify([1, 2, 3, 4, 5], 2) -> [[1, 2], [3, 4], [5]]
"""


# --- Your solution ---
def chunkify(items, size):
    """Split items into batches of at most `size`."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: basic
    assert chunkify([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]], "FAIL test1"

    # Test 2: exact division
    assert chunkify([1, 2, 3, 4], 2) == [[1, 2], [3, 4]], "FAIL test2"

    # Test 3: size bigger than list
    assert chunkify([1, 2], 10) == [[1, 2]], "FAIL test3"

    # Test 4: empty input
    assert chunkify([], 3) == [], "FAIL test4"

    # Test 5: size 1
    assert chunkify(["a", "b"], 1) == [["a"], ["b"]], "FAIL test5"

    # Test 6: invalid size
    for bad in (0, -1):
        try:
            chunkify([1], bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"FAIL test6: size={bad} should raise ValueError")

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
