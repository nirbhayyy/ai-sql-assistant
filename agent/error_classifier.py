from typing import Literal


ErrorType = Literal[
    "none",
    "correctable",
    "security",
    "system",
    "unknown"
]


def classify_error(error: str) -> ErrorType:

    if not error or not error.strip():
        return "none"

    error = error.lower().strip()

    security_errors = [
        "unauthorized",
        "access denied",
        "permission denied",
        "only select",
        "only one sql statement",
        "blocked expression",
        "not allowed"
    ]

    system_errors = [
        "connection failed",
        "connection refused",
        "database query execution failed",
        "timeout",
        "unable to parse mcp response"
    ]

    correctable_errors = [
        "column not resolved",
        "column could not be resolved",
        "syntax error",
        "parse error",
        "ambiguous column",
        "invalid sql"
    ]

    if any(msg in error for msg in security_errors):
        return "security"

    if any(msg in error for msg in system_errors):
        return "system"

    if any(msg in error for msg in correctable_errors):
        return "correctable"

    return "unknown"