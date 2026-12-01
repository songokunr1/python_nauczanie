"""
Task solution 4: Sparsuj date z 3 formatow.
"""

from datetime import datetime


def parse_date(s):
    """Sparsuj date. Zwraca 'YYYY-MM-DD' albo None."""
    if not s:
        return None

    formats = ["%Y-%m-%d", "%d/%m/%Y", "%Y%m%d"]

    for fmt in formats:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue

    return None


# --- TESTS ---
def run_tests():
    assert parse_date("2024-01-15") == "2024-01-15"
    assert parse_date("15/01/2024") == "2024-01-15"
    assert parse_date("20240115") == "2024-01-15"

    assert parse_date("abc") is None
    assert parse_date("") is None

    assert parse_date("2023-12-25") == "2023-12-25"
    assert parse_date("25/12/2023") == "2023-12-25"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

