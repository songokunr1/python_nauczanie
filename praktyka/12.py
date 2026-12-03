"""
Task 12: Deep-merge two dicts.

Write a function `deep_merge(base, override)` that returns a NEW dict with
`override` applied on top of `base`:

Rules:
  - when both sides have a dict for the same key, merge them recursively
  - otherwise the value from `override` wins
  - keys only in `base` are kept; keys only in `override` are added
  - neither input dict may be modified

Example:
    deep_merge({"a": {"x": 1, "y": 2}}, {"a": {"y": 9}, "b": 3})
    -> {"a": {"x": 1, "y": 9}, "b": 3}
"""


# --- Your solution ---
def deep_merge(base, override):
    """Recursively merge override on top of base."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: nested merge, override wins
    base = {"a": {"x": 1, "y": 2}, "keep": True}
    override = {"a": {"y": 9}, "b": 3}
    result = deep_merge(base, override)
    assert result == {"a": {"x": 1, "y": 9}, "keep": True, "b": 3}, f"FAIL test1: {result}"

    # Test 2: inputs unchanged
    assert base == {"a": {"x": 1, "y": 2}, "keep": True}, "FAIL test2a"
    assert override == {"a": {"y": 9}, "b": 3}, "FAIL test2b"

    # Test 3: non-dict replaces dict
    assert deep_merge({"a": {"x": 1}}, {"a": 5}) == {"a": 5}, "FAIL test3"

    # Test 4: dict replaces non-dict
    assert deep_merge({"a": 5}, {"a": {"x": 1}}) == {"a": {"x": 1}}, "FAIL test4"

    # Test 5: deep nesting
    r = deep_merge({"a": {"b": {"c": 1, "d": 2}}}, {"a": {"b": {"d": 99}}})
    assert r == {"a": {"b": {"c": 1, "d": 99}}}, f"FAIL test5: {r}"

    # Test 6: empty dicts
    assert deep_merge({}, {}) == {}, "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
