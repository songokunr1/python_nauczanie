"""
Task solution 15: Wykrywanie nakladajacych sie przedzialow.
"""


def has_overlap(intervals):
    """Sortujemy po starcie i sprawdzamy sasiednie polotwarte przedzialy."""
    if len(intervals) < 2:
        return False
    ordered = sorted(intervals)
    prev_end = None
    for start, end in ordered:
        if end == start:  # zerowa dlugosc — nigdy nie naklada sie
            continue
        if prev_end is not None and start < prev_end:
            return True
        if prev_end is None or end > prev_end:
            prev_end = end
    return False


# --- TESTS ---
def run_tests():
    assert has_overlap([(1, 5), (4, 8)]) is True, "FAIL test1"
    assert has_overlap([(1, 2), (2, 3)]) is False, "FAIL test2"
    assert has_overlap([(10, 20), (1, 5), (4, 11)]) is True, "FAIL test3"
    assert has_overlap([(1, 5), (3, 3)]) is False, "FAIL test4"
    assert has_overlap([(0, 1), (2, 3), (4, 5), (6, 7)]) is False, "FAIL test5"
    assert has_overlap([]) is False, "FAIL test6a"
    assert has_overlap([(1, 2)]) is False, "FAIL test6b"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
