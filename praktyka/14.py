"""
Task 14: Top-N per group.

You get a list of dicts like:
    {"dept": "IT", "name": "ann", "score": 90}

Write a function `top_n(rows, n)` that returns, for each "dept", the top `n`
rows by "score" (descending). The result is ONE flat list: groups in order of
first appearance, rows inside a group sorted by score descending.

Rules:
  - ties in score keep their original input order (stable sort)
  - rows missing "dept", "name" or a numeric "score" are skipped
  - if a group has fewer than n rows, return all of them

Example:
    top_n([{"dept": "A", "name": "x", "score": 5},
           {"dept": "A", "name": "y", "score": 9},
           {"dept": "B", "name": "z", "score": 1}], 1)
    -> [{"dept": "A", "name": "y", "score": 9},
        {"dept": "B", "name": "z", "score": 1}]
"""


# --- Your solution ---
def top_n(rows, n):
    """Return top n rows by score for each dept."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    rows = [
        {"dept": "IT", "name": "ann", "score": 90},
        {"dept": "IT", "name": "bob", "score": 95},
        {"dept": "IT", "name": "cid", "score": 92},
        {"dept": "HR", "name": "dee", "score": 60},
    ]
    # Test 1: top 2 per group
    result = top_n(rows, 2)
    assert [(r["dept"], r["name"]) for r in result] == [
        ("IT", "bob"), ("IT", "cid"), ("HR", "dee")
    ], f"FAIL test1: {result}"

    # Test 2: n bigger than group
    result2 = top_n(rows, 10)
    assert [r["name"] for r in result2] == ["bob", "cid", "ann", "dee"], "FAIL test2"

    # Test 3: ties keep input order
    rows3 = [
        {"dept": "A", "name": "first", "score": 5},
        {"dept": "A", "name": "second", "score": 5},
    ]
    assert [r["name"] for r in top_n(rows3, 2)] == ["first", "second"], "FAIL test3"

    # Test 4: invalid rows skipped
    rows4 = [
        {"dept": "A", "name": "ok", "score": 1},
        {"dept": None, "name": "x", "score": 9},
        {"dept": "A", "score": 9},
        {"dept": "A", "name": "bad", "score": None},
    ]
    assert top_n(rows4, 5) == [{"dept": "A", "name": "ok", "score": 1}], "FAIL test4"

    # Test 5: empty input
    assert top_n([], 3) == [], "FAIL test5"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
