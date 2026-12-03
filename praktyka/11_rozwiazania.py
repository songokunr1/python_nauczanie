"""
Task solution 11: Bezpieczne pobranie z zagniezdzonego dict po sciezce.
"""


def get_path(d, path):
    """Zwroc wartosc pod sciezka typu 'a.b.c' lub None, gdy jej brak."""
    if not path:
        return None
    cur = d
    for part in path.split("."):
        if not isinstance(cur, dict):
            return None
        cur = cur.get(part)
        if cur is None:
            return None
    return cur


# --- TESTS ---
def run_tests():
    data = {"user": {"address": {"city": "Warszawa"}, "name": "Jan"}, "active": True}

    assert get_path(data, "user.address.city") == "Warszawa", "FAIL test1"
    assert get_path(data, "active") is True, "FAIL test2"
    assert get_path(data, "user.phone.number") is None, "FAIL test3"
    assert get_path(data, "user.name.first") is None, "FAIL test4"
    assert get_path({"a": {"b": None}}, "a.b") is None, "FAIL test5"
    assert get_path(data, "") is None, "FAIL test6"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
