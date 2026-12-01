"""
Task solution 2: Znajdz najnowszy wiersz dla kazdego id.
"""


def get_latest(rows):
    """Zwraca liste - jeden wiersz na kazde id (ten z najwiekszym ts)."""
    latest = {}
    for row in rows:
        rid = row["id"]
        if rid not in latest or row["ts"] > latest[rid]["ts"]:
            latest[rid] = row
    return list(latest.values())


# --- TESTS ---
def run_tests():
    rows = [
        {"id": 1, "ts": "2024-01-01", "val": "old"},
        {"id": 1, "ts": "2024-06-01", "val": "new"},
        {"id": 2, "ts": "2024-03-01", "val": "only"},
    ]
    result = get_latest(rows)
    assert len(result) == 2
    assert result[0]["val"] == "new"
    assert result[1]["val"] == "only"

    result2 = get_latest([{"id": 1, "ts": "2024-01-01", "val": "a"}])
    assert result2 == [{"id": 1, "ts": "2024-01-01", "val": "a"}]

    assert get_latest([]) == []

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()

