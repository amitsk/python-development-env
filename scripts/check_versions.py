#!/usr/bin/env python3
"""Compare the versions documented in VERSIONS.md with the latest releases.

Exit codes:
    0  everything matches
    1  at least one documented version is out of date
    2  a lookup failed (network/API error)
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSIONS_FILE = ROOT / "VERSIONS.md"
TIMEOUT_SECONDS = 20


def fetch_json(url: str) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-dev-env-version-check",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.load(response)


def latest_pypi(package: str) -> str:
    return fetch_json(f"https://pypi.org/pypi/{package}/json")["info"]["version"]


def latest_github(repo: str) -> str:
    return fetch_json(f"https://api.github.com/repos/{repo}/releases/latest")["tag_name"]


def normalize(version: str) -> str:
    return version.strip().lstrip("vV")


def matches(expected: str, latest: str) -> bool:
    """Support exact pins (1.2.3), minor wildcards (2.1.x), and major pins (v7)."""
    expected = normalize(expected)
    latest = normalize(latest)

    if expected.endswith(".x"):
        prefix = expected[:-2]
        return latest == prefix or latest.startswith(f"{prefix}.")

    if "." not in expected:
        return latest.split(".")[0] == expected

    return latest == expected


def parse_rows(text: str) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue

        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0] in {"Component", "---"}:
            continue

        version = re.search(r"`([^`]+)`", cells[1])
        if version:
            rows.append((cells[0], version.group(1), cells[2]))

    return rows


def main() -> int:
    rows = parse_rows(VERSIONS_FILE.read_text(encoding="utf-8"))
    out_of_date: list[tuple[str, str, str]] = []
    errors: list[tuple[str, str]] = []
    checked = 0

    for name, expected, check in rows:
        try:
            if check.startswith("pypi:"):
                latest = latest_pypi(check.removeprefix("pypi:"))
            elif check.startswith("github:"):
                latest = latest_github(check.removeprefix("github:"))
            else:
                continue
        except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
            errors.append((name, str(exc)))
            continue

        checked += 1
        if not matches(expected, latest):
            out_of_date.append((name, expected, latest))

    print(f"Checked {checked} pinned version(s) against upstream releases.\n")

    if out_of_date:
        print("Out-of-date versions:")
        for name, expected, latest in out_of_date:
            print(f"  - {name}: guide has {expected}, latest is {latest}")
        print("\nUpdate VERSIONS.md (and the chapters that quote the version), then re-run this script.")

    if errors:
        print("\nLookup failures:")
        for name, message in errors:
            print(f"  - {name}: {message}")

    if errors:
        return 2
    if out_of_date:
        return 1
    print("All documented versions are current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
