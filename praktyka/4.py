"""
Task 4: Parse a date string from 3 formats into "YYYY-MM-DD".

Input: a string in one of these formats:
  - "2024-01-15"       (ISO)
  - "15/01/2024"       (DD/MM/YYYY)
  - "20240115"         (YYYYMMDD)

Write a function `parse_date(s)` that tries each format.
Return a string "YYYY-MM-DD", or None if parsing fails.
"""

from datetime import datetime


# --- Your solution ---
def parse_date(s):
    """Parse a date. Returns 'YYYY-MM-DD' or None."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: three valid formats
    assert parse_date("2024-01-15") == "2024-01-15", "FAIL test1a"
    assert parse_date("15/01/2024") == "2024-01-15", "FAIL test1b"
    assert parse_date("20240115") == "2024-01-15", "FAIL test1c"

    # Test 2: bad data
    assert parse_date("abc") is None, "FAIL test2a"
    assert parse_date("") is None, "FAIL test2b"

    # Test 3: another date
    assert parse_date("2023-12-25") == "2023-12-25", "FAIL test3"
    assert parse_date("25/12/2023") == "2023-12-25", "FAIL test3b"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

