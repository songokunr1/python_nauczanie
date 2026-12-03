"""
Task 16: CSV-like parsing with a header.

You get raw CSV-ish lines (comma-separated, no quotes, no escapes):
    "id,name,amount"
    "1,alice,10.5"
    "2,bob"
    "3,carol,7,x"

Write a function `parse_csv(lines)` that:
  - uses the FIRST line as the header (column names)
  - returns a list of dicts for data lines
  - a row with too FEW values gets None for the missing columns
  - a row with too MANY values is skipped entirely
  - blank lines are skipped
  - numeric values stay strings (no conversion)

Example:
    parse_csv(["a,b", "1,2", "3"])
    -> [{"a": "1", "b": "2"}, {"a": "3", "b": None}]
"""


# --- Your solution ---
def parse_csv(lines):
    """Parse header + rows into dicts; pad missing with None, skip extra."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: basic + padding + extra skipped
    lines = ["id,name,amount", "1,alice,10.5", "2,bob", "3,carol,7,x", "", "4,dan,1"]
    result = parse_csv(lines)
    assert result == [
        {"id": "1", "name": "alice", "amount": "10.5"},
        {"id": "2", "name": "bob", "amount": None},
        {"id": "4", "name": "dan", "amount": "1"},
    ], f"FAIL test1: {result}"

    # Test 2: header only
    assert parse_csv(["a,b"]) == [], "FAIL test2"

    # Test 3: no lines at all
    assert parse_csv([]) == [], "FAIL test3"

    # Test 4: short row padded with None
    assert parse_csv(["a,b", "1"]) == [{"a": "1", "b": None}], "FAIL test4"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
