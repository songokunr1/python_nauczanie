"""
Task 3: Merge two lists of dicts with different keys.

df1 has keys {"name", "age"}.
df2 has keys {"name", "city"}.

Write a function `merge(df1, df2)` that returns a single list of dicts
with ALL keys ("name", "age", "city").
If a row is missing a key, fill it with None.
"""


# --- Your solution ---
def merge(df1, df2):
    """Merge two lists of dicts. Fill missing keys with None."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: different keys
    df1 = [{"name": "Ala", "age": 30}]
    df2 = [{"name": "Kot", "city": "Warszawa"}]
    result = merge(df1, df2)
    assert len(result) == 2, f"FAIL test1 len: {result}"
    assert result[0]["age"] == 30
    assert result[0].get("city") is None, f"FAIL test1: {result[0]}"
    assert result[1]["city"] == "Warszawa"
    assert result[1].get("age") is None, f"FAIL test1: {result[1]}"

    # Test 2: same set of keys
    df3 = [{"x": 1}, {"x": 2}]
    result2 = merge(df3, [])
    assert result2 == [{"x": 1}, {"x": 2}], f"FAIL test2: {result2}"

    # Test 3: both empty
    assert merge([], []) == [], "FAIL test3"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

