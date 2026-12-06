"""Evaluate a synthetic CI fixture. No network access or side effects."""
import json
import sys
from pathlib import Path


def verdict(data):
    required = data["required"]
    if not isinstance(required, list) or not required or any(
        not isinstance(name, str) or not name for name in required
    ) or len(set(required)) != len(required):
        raise ValueError("required must contain distinct check names")

    checks = data["checks"]
    if not isinstance(checks, list):
        raise ValueError("checks must be a list")
    rows = {}
    for row in checks:
        name, code = row["name"], row["exit_code"]
        if not isinstance(name, str) or not name or type(code) is not int:
            raise ValueError("invalid check")
        if name in rows:
            return 2, f"EVIDENCE_INCOMPLETE: duplicate check {name}"
        rows[name] = code

    failures = [f"{name} exited {rows[name]}" for name in required if rows.get(name, 0)]
    if failures:
        return 1, "FAIL: " + "; ".join(failures)
    missing = [name for name in required if name not in rows]
    if missing:
        return 2, "EVIDENCE_INCOMPLETE: missing " + ", ".join(missing)
    if data["job_conclusion"] != "success":
        return 2, "EVIDENCE_INCOMPLETE: check results and job conclusion disagree"
    return 0, "PASS: all required checks exited 0"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 examples/check_ci.py <fixture.json>")
    try:
        code, result = verdict(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        code, result = 2, f"EVIDENCE_INCOMPLETE: {exc}"
    print(result)
    sys.exit(code)
