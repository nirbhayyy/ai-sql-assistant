from agent.error_classifier import classify_error


test_cases = [
    ("Column not resolved: salary", "correctable"),
    ("SQL syntax error", "correctable"),
    ("Ambiguous column name", "correctable"),
    ("Unauthorized table: auth_user", "security"),
    ("Unauthorized function: pg_sleep", "security"),
    ("Only SELECT queries are allowed", "security"),
    ("Only one SQL Statement is Allowed", "security"),
    ("Database query execution failed", "system"),
    ("Connection refused", "system"),
    ("Unable to parse MCP response", "system"),
    ("Query timeout", "system"),
    ("Unexpected error", "unknown"),
    ("", "none")
]

passed = 0

for error, expected in test_cases:

    actual = classify_error(error)

    status = "PASS" if actual == expected else "FAIL"

    if actual == expected:
        passed += 1

    print(f"Error: {error}")
    print(f"Expected: {expected}")
    print(f"Actual: {actual}")
    print(f"Status: {status}")
    print("-" * 50)


print(f"Passed: {passed}/{len(test_cases)}")