"""
Task solution 8: Spłaszczenie zagnieżdżonego dykcjonarza.
"""


def flatten(d, prefix=""):
    """Spłaszczy słownik; klucze łączone znakiem '.'."""
    out = {}
    for key, value in d.items():
        full = f"{prefix}{key}"
        if isinstance(value, dict):
            out.update(flatten(value, f"{full}."))
        else:
            out[full] = value
    return out


# --- TESTS ---
def run_tests():
    assert flatten({"a": {"b": 1}, "c": 2}) == {"a.b": 1, "c": 2}, "FAIL test1"

    result = flatten({"a": {"b": {"c": {"d": 42}}}})
    assert result == {"a.b.c.d": 42}, f"FAIL test2: {result}"

    assert flatten({"a": {}, "b": 1}) == {"b": 1}, f"FAIL test3: {flatten({'a': {}, 'b': 1})}"

    assert flatten({"a": [1, 2]}) == {"a": [1, 2]}, "FAIL test4"
    assert flatten({"x": 1}) == {"x": 1}, "FAIL test5"
    assert flatten({}) == {}, "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
