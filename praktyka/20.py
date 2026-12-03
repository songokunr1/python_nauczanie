"""
Task 20: Merge K sorted lists.

Write a function `merge_k(lists)` that merges any number of already-sorted
lists into ONE sorted list.

Rules:
  - input lists may be empty; the outer list may be empty too -> []
  - you may NOT flatten everything and call sorted() at the end —
    use heapq.merge or a manual heap so the algorithm stays O(N log K)
  - do not modify the input lists
  - duplicates are preserved

Example:
    merge_k([[1, 5, 9], [2, 3], [], [4]]) -> [1, 2, 3, 4, 5, 9]
"""

import heapq  # available if you want it


# --- Your solution ---
def merge_k(lists):
    """Merge sorted lists into one sorted list."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: basic
    assert merge_k([[1, 5, 9], [2, 3], [], [4]]) == [1, 2, 3, 4, 5, 9], "FAIL test1"

    # Test 2: empty outer list
    assert merge_k([]) == [], "FAIL test2"

    # Test 3: duplicates preserved
    assert merge_k([[1, 1], [1]]) == [1, 1, 1], "FAIL test3"

    # Test 4: single list passthrough (as new list)
    src = [1, 2, 3]
    result = merge_k([src])
    assert result == [1, 2, 3], "FAIL test4a"
    assert result is not src, "FAIL test4b (must return a new list)"

    # Test 5: all empty
    assert merge_k([[], [], []]) == [], "FAIL test5"

    # Test 6: negative and float values
    assert merge_k([[-2, 0.5], [-10, -3]]) == [-10, -3, -2, 0.5], "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
