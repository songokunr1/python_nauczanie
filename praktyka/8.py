"""
Task 8: Flatten a nested dict.

Write a function `flatten(d)` that takes a dict which may contain nested
dicts and returns ONE flat dict where nested keys are joined with ".".

Rules:
  - keys are joined with "." (e.g. {"a": {"b": 1}} -> {"a.b": 1})
  - an empty nested dict contributes NOTHING (no key, no placeholder)
  - non-dict values (including lists) are left as-is
  - nesting can be arbitrarily deep

Example:
    flatten({"a": {"b": 1, "c": {"d": 2}}, "e": 3})
    -> {"a.b": 1, "a.c.d": 2, "e": 3}
"""


# --- Your solution ---
def flatten(d):
    """Flatten a nested dict; join keys with '.'."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: basic
    assert flatten({"a": {"b": 1}, "c": 2}) == {"a.b": 1, "c": 2}, "FAIL test1"

    # Test 2: deep nesting
    result = flatten({"a": {"b": {"c": {"d": 42}}}})
    assert result == {"a.b.c.d": 42}, f"FAIL test2: {result}"

    # Test 3: empty nested dict contributes nothing
    assert flatten({"a": {}, "b": 1}) == {"b": 1}, f"FAIL test3: {flatten({'a': {}, 'b': 1})}"

    # Test 4: lists are values, not traversed
    assert flatten({"a": [1, 2]}) == {"a": [1, 2]}, "FAIL test4"

    # Test 5: flat input stays flat
    assert flatten({"x": 1}) == {"x": 1}, "FAIL test5"

    # Test 6: empty dict
    assert flatten({}) == {}, "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
