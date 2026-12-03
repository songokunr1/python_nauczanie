"""
Task solution 10: Podział listy na batche.
"""


def chunkify(items, size):
    """Podziel liste na batche o maksymalnej wielkosci `size`."""
    if not isinstance(size, int) or isinstance(size, bool) or size < 1:
        raise ValueError("size must be a positive int")
    return [items[i:i + size] for i in range(0, len(items), size)]


# --- TESTS ---
def run_tests():
    assert chunkify([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]], "FAIL test1"
    assert chunkify([1, 2, 3, 4], 2) == [[1, 2], [3, 4]], "FAIL test2"
    assert chunkify([1, 2], 10) == [[1, 2]], "FAIL test3"
    assert chunkify([], 3) == [], "FAIL test4"
    assert chunkify(["a", "b"], 1) == [["a"], ["b"]], "FAIL test5"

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
