"""
Task 19: Validate a record against a schema.

A schema is a dict mapping field names to types, e.g.:
    {"id": int, "name": str, "score": float}

Write a function `validate(record, schema)` that returns a list of error
strings (empty list means the record is valid). Check, in this order per
field (iterate fields alphabetically):
  - field missing in record          -> "missing: <field>"
  - field present but wrong type     -> "bad_type: <field> expected <typename>"

Type rules:
  - int accepts int but NOT bool and NOT float
  - float accepts float AND int (int is a valid float)
  - str accepts str only

Example:
    validate({"name": 5}, {"id": int, "name": str})
    -> ["missing: id", "bad_type: name expected str"]
"""


# --- Your solution ---
def validate(record, schema):
    """Return a list of validation error strings."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    schema = {"id": int, "name": str, "score": float}

    # Test 1: valid record
    assert validate({"id": 1, "name": "a", "score": 2.5}, schema) == [], "FAIL test1"

    # Test 2: int accepted for float field
    assert validate({"id": 1, "name": "a", "score": 2}, schema) == [], "FAIL test2"

    # Test 3: missing + bad type, alphabetical order
    result = validate({"name": 5}, schema)
    assert result == ["missing: id", "bad_type: name expected str", "missing: score"], f"FAIL test3: {result}"

    # Test 4: bool is not int
    assert validate({"id": True, "name": "a", "score": 1}, schema) == [
        "bad_type: id expected int"
    ], "FAIL test4"

    # Test 5: float is not int
    assert validate({"id": 1.5, "name": "a", "score": 1}, schema) == [
        "bad_type: id expected int"
    ], "FAIL test5"

    # Test 6: extra fields are fine
    assert validate({"id": 1, "name": "a", "score": 1, "extra": "x"}, schema) == [], "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
