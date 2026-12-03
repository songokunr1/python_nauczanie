"""
Task solution 20: Scalanie K posortowanych list.
"""

import heapq


def merge_k(lists):
    """Pol posortowane liste w jedna posortowana (list) — bez pelnego sortowania."""
    # heapq.merge lacza posortowane iteratory w czasie O(N log K)
    return list(heapq.merge(*lists))


# --- TESTS ---
def run_tests():
    assert merge_k([[1, 5, 9], [2, 3], [], [4]]) == [1, 2, 3, 4, 5, 9], "FAIL test1"
    assert merge_k([]) == [], "FAIL test2"
    assert merge_k([[1, 1], [1]]) == [1, 1, 1], "FAIL test3"

    src = [1, 2, 3]
    result = merge_k([src])
    assert result == [1, 2, 3], "FAIL test4a"
    assert result is not src, "FAIL test4b"

    assert merge_k([[], [], []]) == [], "FAIL test5"
    assert merge_k([[-2, 0.5], [-10, -3]]) == [-10, -3, -2, 0.5], "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
