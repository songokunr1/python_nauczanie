"""
Task solution 14: Top-N per grupa.
"""


def top_n(rows, n):
    """Dla kazdego dept zwruc n najlepszych wierszy po score (malejaco)."""
    groups = {}  # dept -> lista wierszy (kolejnosc wejsciowa)
    order = []
    for row in rows:
        dept, name, score = row.get("dept"), row.get("name"), row.get("score")
        if not dept or not name:
            continue
        if not isinstance(score, (int, float)) or isinstance(score, bool):
            continue
        if dept not in groups:
            groups[dept] = []
            order.append(dept)
        groups[dept].append(row)

    out = []
    for dept in order:
        # sort stabilny: remis zachowuje kolejnosc wejsciowa
        ranked = sorted(groups[dept], key=lambda r: -r["score"])
        out.extend(ranked[:n])
    return out


# --- TESTS ---
def run_tests():
    rows = [
        {"dept": "IT", "name": "ann", "score": 90},
        {"dept": "IT", "name": "bob", "score": 95},
        {"dept": "IT", "name": "cid", "score": 92},
        {"dept": "HR", "name": "dee", "score": 60},
    ]
    result = top_n(rows, 2)
    assert [(r["dept"], r["name"]) for r in result] == [
        ("IT", "bob"), ("IT", "cid"), ("HR", "dee")
    ], f"FAIL test1: {result}"

    result2 = top_n(rows, 10)
    assert [r["name"] for r in result2] == ["bob", "cid", "ann", "dee"], "FAIL test2"

    rows3 = [
        {"dept": "A", "name": "first", "score": 5},
        {"dept": "A", "name": "second", "score": 5},
    ]
    assert [r["name"] for r in top_n(rows3, 2)] == ["first", "second"], "FAIL test3"

    rows4 = [
        {"dept": "A", "name": "ok", "score": 1},
        {"dept": None, "name": "x", "score": 9},
        {"dept": "A", "score": 9},
        {"dept": "A", "name": "bad", "score": None},
    ]
    assert top_n(rows4, 5) == [{"dept": "A", "name": "ok", "score": 1}], "FAIL test4"

    assert top_n([], 3) == [], "FAIL test5"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
