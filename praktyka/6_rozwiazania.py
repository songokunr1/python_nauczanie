"""
Task solution 6: Agregacja per user (group-by).
"""


def aggregate(rows):
    """Policz sume amountow i liczbe wierszy per user."""
    result = {}
    for row in rows:
        user = row.get("user")
        amount = row.get("amount")
        if not user:
            continue
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            continue
        if user not in result:
            result[user] = {"total": 0, "count": 0}
        result[user]["total"] += amount
        result[user]["count"] += 1
    return result


# --- TESTS ---
def run_tests():
    rows = [
        {"user": "alice", "amount": 10},
        {"user": "bob", "amount": 3},
        {"user": "alice", "amount": 2.5},
    ]
    result = aggregate(rows)
    assert result == {
        "alice": {"total": 12.5, "count": 2},
        "bob": {"total": 3, "count": 1},
    }, f"FAIL test1: {result}"

    rows2 = [
        {"user": None, "amount": 5},
        {"amount": 5},
        {"user": "bob", "amount": None},
        {"user": "bob", "amount": "x"},
        {"user": "bob", "amount": 1},
    ]
    assert aggregate(rows2) == {"bob": {"total": 1, "count": 1}}, f"FAIL test2: {aggregate(rows2)}"

    assert aggregate([]) == {}, "FAIL test3"
    assert aggregate([{"user": None, "amount": 1}]) == {}, "FAIL test4"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
