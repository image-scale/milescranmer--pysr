import re


def parse_log(log: str) -> dict[str, str]:
    """Parse test runner output into per-test results.

    Args:
        log: Full stdout+stderr output of `bash run_test.sh 2>&1`.

    Returns:
        Dict mapping test_id to status string: "PASSED", "FAILED", "SKIPPED", or "ERROR".
    """
    results = {}

    # Strip ANSI escape codes
    log = re.sub(r'\x1b\[[0-9;]*[mK]', '', log)

    # Match pytest verbose lines:
    # "tests/foo.py::Class::test_name PASSED [ 50%]"
    # "tests/foo.py::Class::test_name FAILED [ 50%]"
    # "tests/foo.py::Class::test_name SKIPPED [ 50%]"
    # "tests/foo.py::Class::test_name ERROR [ 50%]"
    pattern = re.compile(
        r'^([\w/._-]+(?:::[^\s]+)+)\s+(PASSED|FAILED|SKIPPED|ERROR)\s+\[',
        re.MULTILINE,
    )

    for m in pattern.finditer(log):
        test_id = m.group(1)
        status = m.group(2)
        results.setdefault(test_id, status)

    # Also handle collection errors: "ERROR tests/foo.py" with no "::"
    error_pattern = re.compile(
        r'^ERROR\s+([\w/._-]+\.py)\s*$',
        re.MULTILINE,
    )
    for m in error_pattern.finditer(log):
        results.setdefault(m.group(1), 'ERROR')

    return results

