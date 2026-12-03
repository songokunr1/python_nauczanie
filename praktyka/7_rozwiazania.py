"""
Task solution 7: Parsowanie logow serwerowych.
"""

import re

PATTERN = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[[^\]]+\] "(?P<method>\S+) (?P<path>\S+)[^"]*" (?P<status>\d+)\b'
)


def parse_logs(lines):
    """Sparsuj linie logow do dykcjonarzy; pomiń niepoprawne."""
    result = []
    for line in lines:
        m = PATTERN.match(line)
        if not m:
            continue
        result.append({
            "ip": m.group("ip"),
            "method": m.group("method"),
            "path": m.group("path"),
            "status": int(m.group("status")),
        })
    return result


# --- TESTS ---
def run_tests():
    line = '12.34.56.78 - - [10/Jan/2024:13:55:36 +0000] "GET /api/users HTTP/1.1" 200 1234'
    result = parse_logs([line])
    assert result == [
        {"ip": "12.34.56.78", "method": "GET", "path": "/api/users", "status": 200}
    ], f"FAIL test1: {result}"

    assert parse_logs(["junk", "", "a b c"]) == [], f"FAIL test2"

    lines = [
        '5.6.7.8 - - [10/Jan/2024:00:00:00 +0000] "POST /login HTTP/1.1" 401 12',
        "broken line",
        '9.9.9.9 - - [11/Jan/2024:01:02:03 +0000] "DELETE /items/7 HTTP/1.1" 500 0',
    ]
    result3 = parse_logs(lines)
    assert result3 == [
        {"ip": "5.6.7.8", "method": "POST", "path": "/login", "status": 401},
        {"ip": "9.9.9.9", "method": "DELETE", "path": "/items/7", "status": 500},
    ], f"FAIL test3: {result3}"

    assert isinstance(result3[0]["status"], int), "FAIL test4"
    assert parse_logs([]) == [], "FAIL test5"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
