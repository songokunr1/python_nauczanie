"""
Task solution 5: Wyczysc tekst.
"""


def clean(values):
    """Wyczysc liste stringow."""
    result = []
    for v in values:
        if v is None:
            result.append("")
            continue
        s = v.strip().lower()
        # split() dzieli po dowolnych bialych znakach, join laczy z "_"
        s = "_".join(s.split())
        result.append(s)
    return result


# --- TESTS ---
def run_tests():
    result = clean(["  Hello  World  ", "FOO BAR"])
    assert result == ["hello_world", "foo_bar"], f"FAIL test1: {result}"

    result2 = clean([None, "OK"])
    assert result2 == ["", "ok"], f"FAIL test2: {result2}"

    assert clean(["hello_world"]) == ["hello_world"], "FAIL test3"

    assert clean([]) == [], "FAIL test4"

    assert clean(["a     b"]) == ["a_b"], f"FAIL test5: {clean(['a     b'])}"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

