"""
Task solution 9: Dense rank (bez luk).
"""


def dense_rank(rows):
    """Dodaj pole 'rank' (1 = najwyższy wynik), gęsto, bez luk."""
    valid = []
    for row in rows:
        team = row.get("team")
        score = row.get("score")
        if not team:
            continue
        if not isinstance(score, (int, float)) or isinstance(score, bool):
            continue
        valid.append(row)

    # unikalne wyniki od największego -> mapuj na 1, 2, 3, ...
    distinct_scores = sorted({row["score"] for row in valid}, reverse=True)
    rank_of = {score: i + 1 for i, score in enumerate(distinct_scores)}

    return [{**row, "rank": rank_of[row["score"]]} for row in valid]


# --- TESTS ---
def run_tests():
    rows = [
        {"team": "A", "score": 100},
        {"team": "B", "score": 90},
        {"team": "C", "score": 90},
        {"team": "D", "score": 80},
    ]
    result = dense_rank(rows)
    assert [r["rank"] for r in result] == [1, 2, 2, 3], f"FAIL test1: {result}"
    assert [r["team"] for r in result] == ["A", "B", "C", "D"], "FAIL test2"

    rows3 = [{"team": "X", "score": 5}, {"team": "Y", "score": 5}]
    assert [r["rank"] for r in dense_rank(rows3)] == [1, 1], "FAIL test3"

    rows4 = [
        {"team": "A", "score": 10},
        {"team": None, "score": 20},
        {"score": 30},
        {"team": "B", "score": "bad"},
        {"team": "C", "score": 5},
    ]
    result4 = dense_rank(rows4)
    assert result4 == [
        {"team": "A", "score": 10, "rank": 1},
        {"team": "C", "score": 5, "rank": 2},
    ], f"FAIL test4: {result4}"

    assert dense_rank([]) == [], "FAIL test5"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
