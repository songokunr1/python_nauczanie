"""
Task 6: Group-by aggregation.

You get a list of dicts like:
    {"user": "alice", "amount": 10.5}
    {"user": "bob",   "amount": 3}
    ...

Write a function `aggregate(rows)` that returns a dict mapping each user to:
    {"total": <suma amountow>, "count": <liczba wierszy>}

Rules:
  - rows with missing/None "user" key are skipped
  - rows with missing/None/"amount" that is not a number are skipped
  - users with no valid rows should NOT appear in the result

Example:
    aggregate([{"user": "a", "amount": 1}, {"user": "a", "amount": 2}])
    -> {"a": {"total": 3, "count": 2}}
"""


# --- Your solution ---
def aggregate(rows):
    """Sum amounts and count rows per user."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: basic
    rows = [
        {"user": "alice", "amount": 10},
        {"user": "bob", "amount": 3},
        {"user": "alice", "amount": 2.5},
    ]
    result = aggregate(rows)
    assert result == {
        "alice": {"total": 12.5, "count": 2},
        "bob": {"total": 3, "count": 1},
    }, f"FAIL test1: {result}"

    # Test 2: bad rows skipped
    rows2 = [
        {"user": None, "amount": 5},
        {"amount": 5},
        {"user": "bob", "amount": None},
        {"user": "bob", "amount": "x"},
        {"user": "bob", "amount": 1},
    ]
    assert aggregate(rows2) == {"bob": {"total": 1, "count": 1}}, f"FAIL test2: {aggregate(rows2)}"

    # Test 3: empty input
    assert aggregate([]) == {}, "FAIL test3"

    # Test 4: all invalid
    assert aggregate([{"user": None, "amount": 1}]) == {}, "FAIL test4"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
