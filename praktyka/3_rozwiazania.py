"""
Task solution 3: Polacz dwie liste dykcjonarzy z roznymi kluczami.
"""


def merge(df1, df2):
    """Polacz dwie liste dykcjonarzy. Uzupelnij brakujace klucze = None."""
    # Zbierz wszystkie klucze z obu list
    all_keys = set()
    for row in df1 + df2:
        all_keys.update(row.keys())
    # Kazdy wiersz uzupelnij brakujacymi kluczami
    result = []
    for row in df1 + df2:
        full_row = {k: row.get(k) for k in sorted(all_keys)}
        result.append(full_row)
    return result


# --- TESTS ---
def run_tests():
    df1 = [{"name": "Ala", "age": 30}]
    df2 = [{"name": "Kot", "city": "Warszawa"}]
    result = merge(df1, df2)
    assert len(result) == 2
    assert result[0]["age"] == 30
    assert result[0].get("city") is None
    assert result[1]["city"] == "Warszawa"
    assert result[1].get("age") is None

    df3 = [{"x": 1}, {"x": 2}]
    result2 = merge(df3, [])
    assert result2 == [{"x": 1}, {"x": 2}]

    assert merge([], []) == []

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

