"""
Task solution 16: Parsowanie CSV z naglowkiem.
"""


def parse_csv(lines):
    """Pierwsza linia to naglowek; uzupelnia brakujace pola None, nadmiar -> skip."""
    if not lines:
        return []
    header = lines[0].split(",")
    width = len(header)
    out = []
    for line in lines[1:]:
        if not line:
            continue
        parts = line.split(",")
        if len(parts) > width:
            continue
        while len(parts) < width:
            parts.append(None)
        out.append(dict(zip(header, parts)))
    return out


# --- TESTS ---
def run_tests():
    lines = ["id,name,amount", "1,alice,10.5", "2,bob", "3,carol,7,x", "", "4,dan,1"]
    result = parse_csv(lines)
    assert result == [
        {"id": "1", "name": "alice", "amount": "10.5"},
        {"id": "2", "name": "bob", "amount": None},
        {"id": "4", "name": "dan", "amount": "1"},
    ], f"FAIL test1: {result}"

    assert parse_csv(["a,b"]) == [], "FAIL test2"
    assert parse_csv([]) == [], "FAIL test3"
    assert parse_csv(["a,b", "1"]) == [{"a": "1", "b": None}], "FAIL test4"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
