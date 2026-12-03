"""
Task 9: Ranking with dense_rank.

You get a list of dicts like:
    {"team": "A", "score": 100}
    {"team": "B", "score": 90}
    ...

Write a function `dense_rank(rows)` that returns a NEW list of dicts:
    {"team": ..., "score": ..., "rank": ...}

Ranking rules (this is "dense_rank", like in SQL):
  - rank 1 goes to the HIGHEST score
  - equal scores get the same rank
  - the next different score gets the next integer rank (no gaps!)

Example:
    scores 100, 90, 90, 80 -> ranks 1, 2, 2, 3
    (as opposed to "rank" which would give 1, 2, 2, 4)

Rules:
  - rows with non-numeric "score" or missing "team" are skipped
  - keep the original input order in the output
"""


# --- Your solution ---
def dense_rank(rows):
    """Add a dense 'rank' field (1 = highest score)."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: ties have no gaps
    rows = [
        {"team": "A", "score": 100},
        {"team": "B", "score": 90},
        {"team": "C", "score": 90},
        {"team": "D", "score": 80},
    ]
    result = dense_rank(rows)
    assert [r["rank"] for r in result] == [1, 2, 2, 3], f"FAIL test1: {result}"

    # Test 2: input order preserved
    assert [r["team"] for r in result] == ["A", "B", "C", "D"], "FAIL test2"

    # Test 3: all equal
    rows3 = [{"team": "X", "score": 5}, {"team": "Y", "score": 5}]
    assert [r["rank"] for r in dense_rank(rows3)] == [1, 1], "FAIL test3"

    # Test 4: invalid rows skipped
    rows4 = [
        {"team": "A", "score": 10},
        {"team": None, "score": 20},
        {"score": 30},
        {"team": "B", "score": "bad"},
        {"team": "C", "score": 5},
    ]
    result4 = dense_rank(rows4)
    assert result4 == [
        {"team": "A", "score": 10, "rank": 1},
        {"team": "C", "score": 5, "rank": 2},
    ], f"FAIL test4: {result4}"

    # Test 5: empty input
    assert dense_rank([]) == [], "FAIL test5"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
