"""
Task 17: Normalize phone numbers to E.164-ish.

Write a function `normalize_phone(raw)` that converts Polish phone numbers to
the format "+48XXXXXXXXX" (plus, country code, 9 digits, no separators).

Input can be any of:
    "12 345 67 89"        -> "+48123456789"
    "+48 123 456 789"     -> "+48123456789"
    "0048123456789"       -> "+48123456789"
    "123-456-789"         -> "+48123456789"

Rules:
  - strip everything that is not a digit or a leading "+"
  - "00" prefix -> "+"; "+48" prefix -> keep digits; bare 9 digits -> add "+48"
  - anything else (wrong length, letters, empty) -> None
  - never raise an exception

Example:
    normalize_phone("+48 12 34 56 789") -> "+48123456789"
    normalize_phone("12345") -> None
"""


# --- Your solution ---
def normalize_phone(raw):
    """Normalize to '+48XXXXXXXXX' or None."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: common formats
    assert normalize_phone("12 345 67 89") == "+48123456789", "FAIL test1a"
    assert normalize_phone("+48 123 456 789") == "+48123456789", "FAIL test1b"
    assert normalize_phone("0048123456789") == "+48123456789", "FAIL test1c"
    assert normalize_phone("123-456-789") == "+48123456789", "FAIL test1d"

    # Test 2: invalid inputs
    assert normalize_phone("12345") is None, "FAIL test2a"
    assert normalize_phone("") is None, "FAIL test2b"
    assert normalize_phone("abc") is None, "FAIL test2c"
    assert normalize_phone("+4812345678") is None, "FAIL test2d"  # 8 digits only
    assert normalize_phone(None) is None, "FAIL test2e"

    # Test 3: already normalized
    assert normalize_phone("+48123456789") == "+48123456789", "FAIL test3"

    # Test 4: other country code -> None (only PL supported)
    assert normalize_phone("+49123456789") is None, "FAIL test4"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
