"""Fail if Plugin Check reports errors or returns an unrecognized result."""

import json
import sys


def check(output):
    output = output.strip()
    if output == "Success: Checks complete. No errors found.":
        return
    try:
        findings = json.loads(output)
    except json.JSONDecodeError as error:
        raise ValueError("Plugin Check returned unrecognized output.") from error
    if not isinstance(findings, list) or not findings:
        raise ValueError("Plugin Check returned an invalid findings list.")
    if any(
        not isinstance(finding, dict) or finding.get("type") not in ("ERROR", "WARNING")
        for finding in findings
    ):
        raise ValueError("Plugin Check returned an invalid finding.")
    if any(finding["type"] == "ERROR" for finding in findings):
        raise ValueError("Plugin Check reported errors.")


if __name__ == "__main__":
    try:
        check(sys.stdin.read())
    except ValueError as error:
        raise SystemExit(str(error)) from error
