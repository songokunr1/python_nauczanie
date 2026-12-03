"""
Task 7: Parse web-server log lines.

Each log line looks like:
    12.34.56.78 - - [10/Jan/2024:13:55:36 +0000] "GET /api/users HTTP/1.1" 200 1234

Write a function `parse_logs(lines)` that returns a list of dicts for the
VALID lines only:
    {"ip": "12.34.56.78", "path": "/api/users", "method": "GET", "status": 200}

Rules:
  - lines that don't match the pattern must be skipped (no exception!)
  - "status" must be an int
  - "ip" is the first token; "method" and "path" are the 1st and 2nd tokens
    inside the quotes; "status" is the token right after the closing quote

Example:
    parse_logs(['1.2.3.4 - - [x] "GET /a HTTP/1.1" 200 5', "junk"])
    -> [{"ip": "1.2.3.4", "method": "GET", "path": "/a", "status": 200}]
"""


# --- Your solution ---
def parse_logs(lines):
    """Parse log lines into dicts; skip invalid lines."""
    raise NotImplementedError("Implement this")


# --- TESTS ---
def run_tests():
    # Test 1: one valid line
    line = '12.34.56.78 - - [10/Jan/2024:13:55:36 +0000] "GET /api/users HTTP/1.1" 200 1234'
    result = parse_logs([line])
    assert result == [
        {"ip": "12.34.56.78", "method": "GET", "path": "/api/users", "status": 200}
    ], f"FAIL test1: {result}"

    # Test 2: invalid lines skipped
    assert parse_logs(["junk", "", "a b c"]) == [], f"FAIL test2: {parse_logs(['junk', '', 'a b c'])}"

    # Test 3: multiple lines, mixed validity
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

    # Test 4: status is int, not str
    assert isinstance(result3[0]["status"], int), "FAIL test4"

    # Test 5: empty input
    assert parse_logs([]) == [], "FAIL test5"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
