"""
Task solution 17: Normalizacja numerow telefonu (PL).
"""


def normalize_phone(raw):
    """Normalizuj do '+48XXXXXXXXX', zwracaj None gdy nie da sie."""
    if not raw:
        return None
    s = raw.strip()
    plus = s.startswith("+")
    digits = "".join(ch for ch in s if ch.isdigit())
    if not digits:
        return None

    if plus:
        # musi byc numerem +48 z 9 cyframi krajowymi
        if not digits.startswith("48") or len(digits) != 11:
            return None
        return "+" + digits
    if digits.startswith("0048") and len(digits) == 13:
        return "+48" + digits[4:]
    if len(digits) == 9:
        return "+48" + digits
    return None


# --- TESTS ---
def run_tests():
    assert normalize_phone("12 345 67 89") == "+48123456789", "FAIL test1a"
    assert normalize_phone("+48 123 456 789") == "+48123456789", "FAIL test1b"
    assert normalize_phone("0048123456789") == "+48123456789", "FAIL test1c"
    assert normalize_phone("123-456-789") == "+48123456789", "FAIL test1d"

    assert normalize_phone("12345") is None, "FAIL test2a"
    assert normalize_phone("") is None, "FAIL test2b"
    assert normalize_phone("abc") is None, "FAIL test2c"
    assert normalize_phone("+4812345678") is None, "FAIL test2d"
    assert normalize_phone(None) is None, "FAIL test2e"

    assert normalize_phone("+48123456789") == "+48123456789", "FAIL test3"
    assert normalize_phone("+49123456789") is None, "FAIL test4"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
