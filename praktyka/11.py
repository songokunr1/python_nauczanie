"""
Task 11: Safe nested lookup (like JSON path).

Write a function `get_path(d, path)` where `path` is a dot-separated string
like "a.b.c". Return the value found at that path, or None if ANY part of
the path is missing or a non-dict is hit before the end.

Rules:
  - path parts are separated by "." (e.g. "user.address.city")
  - a key whose value is None counts as MISSING -> return None
  - empty path "" -> return None
  - never raise an exception

Example:
    get_path({"a": {"b": {"c": 7}}}, "a.b.c") -> 7
    get_path({"a": 1}, "a.b") -> None
"""


# --- Your solution ---
def get_path(d, path):
    """Return value at dot-path, or None if missing."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    data = {"user": {"address": {"city": "Warszawa"}, "name": "Jan"}, "active": True}

    # Test 1: deep hit
    assert get_path(data, "user.address.city") == "Warszawa", "FAIL test1"

    # Test 2: top-level key
    assert get_path(data, "active") is True, "FAIL test2"

    # Test 3: missing intermediate
    assert get_path(data, "user.phone.number") is None, "FAIL test3"

    # Test 4: non-dict on the way
    assert get_path(data, "user.name.first") is None, "FAIL test4"

    # Test 5: value is None counts as missing
    assert get_path({"a": {"b": None}}, "a.b") is None, "FAIL test5"

    # Test 6: empty path
    assert get_path(data, "") is None, "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
