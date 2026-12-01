"""
Task 2: Find the latest row for each id.

You get a list of dicts. Each has "id" and "ts" (a timestamp string).
There are duplicate "id" values.

Write a function `get_latest(rows)` that returns a list with one row
per "id" — the one with the largest "ts".
"""


# --- Your solution ---
def get_latest(rows):
    """Returns one row per id (the one with the largest ts)."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: two ids, duplicates
    rows = [
        {"id": 1, "ts": "2024-01-01", "val": "old"},
        {"id": 1, "ts": "2024-06-01", "val": "new"},
        {"id": 2, "ts": "2024-03-01", "val": "only"},
    ]
    result = get_latest(rows)
    assert len(result) == 2, f"FAIL test1: {result}"
    assert result[0]["val"] == "new", f"FAIL test1: {result}"
    assert result[1]["val"] == "only", f"FAIL test1: {result}"

    # Test 2: single row = no duplicates
    result2 = get_latest([{"id": 1, "ts": "2024-01-01", "val": "a"}])
    assert result2 == [{"id": 1, "ts": "2024-01-01", "val": "a"}], f"FAIL test2: {result2}"

    # Test 3: empty list
    assert get_latest([]) == [], "FAIL test3"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

