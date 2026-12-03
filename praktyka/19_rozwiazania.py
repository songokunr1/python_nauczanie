"""
Task solution 19: Walidacja rekordu wg schematu.
"""


def validate(record, schema):
    """Zwroc liste blędow; pusta lista = rekord poprawny."""
    errors = []
    for field in sorted(schema):
        expected = schema[field]
        if field not in record:
            errors.append(f"missing: {field}")
            continue
        value = record[field]
        ok = _type_ok(value, expected)
        if not ok:
            errors.append(f"bad_type: {field} expected {expected.__name__}")
    return errors


def _type_ok(value, expected):
    if expected is int:
        return isinstance(value, int) and not isinstance(value, bool)
    if expected is float:
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return isinstance(value, expected)


# --- TESTS ---
def run_tests():
    schema = {"id": int, "name": str, "score": float}

    assert validate({"id": 1, "name": "a", "score": 2.5}, schema) == [], "FAIL test1"
    assert validate({"id": 1, "name": "a", "score": 2}, schema) == [], "FAIL test2"

    result = validate({"name": 5}, schema)
    assert result == ["missing: id", "bad_type: name expected str", "missing: score"], f"FAIL test3: {result}"

    assert validate({"id": True, "name": "a", "score": 1}, schema) == [
        "bad_type: id expected int"
    ], "FAIL test4"
    assert validate({"id": 1.5, "name": "a", "score": 1}, schema) == [
        "bad_type: id expected int"
    ], "FAIL test5"
    assert validate({"id": 1, "name": "a", "score": 1, "extra": "x"}, schema) == [], "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
