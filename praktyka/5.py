"""
Task 5: Clean text — strip, lowercase, replace spaces with "_".

You get a list of strings. Write a function `clean(values)` that:
  - strips leading/trailing whitespace
  - converts to lowercase
  - replaces every sequence of spaces with a single "_"
  - maps None to ""

Example: "  Hello  World  " -> "hello_world"
"""


# --- Your solution ---
def clean(values):
    """Clean a list of strings."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: basic     
    result = clean(["  Hello  World  ", "FOO BAR"])
    assert result == ["hello_world", "foo_bar"], f"FAIL test1: {result}"

    # Test 2: None
    result2 = clean([None, "OK"])
    assert result2 == ["", "ok"], f"FAIL test2: {result2}"

    # Test 3: already clean
    assert clean(["hello_world"]) == ["hello_world"], "FAIL test3"

    # Test 4: empty list
    assert clean([]) == [], "FAIL test4"

    # Test 5: multiple spaces
    assert clean(["a     b"]) == ["a_b"], f"FAIL test5: {clean(['a     b'])}"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

