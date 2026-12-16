"""Collect minimized repository evidence from the GitHub REST API."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import quote

BASE = "/repos/AnujDubeyy/Smriti"


def fetch(path, fields, allow_missing=False):
    request = Request(
        "https://api.github.com" + path,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "gemara-onboarding",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )

    try:
        with urlopen(request, timeout=20) as response:
            data = json.load(response)
            status = response.status
    except HTTPError as exc:
        if exc.code != 404 or not allow_missing:
            raise
        status, data = 404, {}

    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")

    payload = {
        key: data[key]
        for key in fields
        if key in data
    }

    if isinstance(payload.get("license"), dict):
        payload["license"] = {
            "spdx_id": payload["license"].get("spdx_id")
        }

    return {
        "coordinate": path,
        "status": status,
        "payload": payload,
        "collected-at": datetime.now(timezone.utc).isoformat(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    repo = fetch(BASE, ["private", "has_issues", "default_branch"])
    branch = repo["payload"].get("default_branch")

    if not isinstance(branch, str) or not branch:
        raise ValueError("Missing default branch")

    snapshot = {
        "repository": repo,
        "branch": fetch(
            BASE + "/branches/" + quote(branch, safe=""),
            ["protected"],
        ),
        "license": fetch(
            BASE + "/license",
            ["license"],
            allow_missing=True,
        ),
    }

    with args.output.open("x") as stream:
        json.dump(snapshot, stream, indent=2)

    print("Evidence saved:", args.output)


if __name__ == "__main__":
    main()
