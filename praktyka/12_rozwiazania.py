"""
Task solution 12: Rekurencyjne scalenie dwoch dictow.
"""


def deep_merge(base, override):
    """Scal `override` na `base`; dicty laczone rekurencyjnie, reszta nadpisywana."""
    out = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = deep_merge(out[key], value)
        else:
            out[key] = value
    return out


# --- TESTS ---
def run_tests():
    base = {"a": {"x": 1, "y": 2}, "keep": True}
    override = {"a": {"y": 9}, "b": 3}
    result = deep_merge(base, override)
    assert result == {"a": {"x": 1, "y": 9}, "keep": True, "b": 3}, f"FAIL test1: {result}"
    assert base == {"a": {"x": 1, "y": 2}, "keep": True}, "FAIL test2a"
    assert override == {"a": {"y": 9}, "b": 3}, "FAIL test2b"

    assert deep_merge({"a": {"x": 1}}, {"a": 5}) == {"a": 5}, "FAIL test3"
    assert deep_merge({"a": 5}, {"a": {"x": 1}}) == {"a": {"x": 1}}, "FAIL test4"

    r = deep_merge({"a": {"b": {"c": 1, "d": 2}}}, {"a": {"b": {"d": 99}}})
    assert r == {"a": {"b": {"c": 1, "d": 99}}}, f"FAIL test5: {r}"

    assert deep_merge({}, {}) == {}, "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
