"""Generate an EvaluationLog from collected evidence."""

import argparse
import json
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4


def boolean_result(record, key, expected):
    value = record.get("payload", {}).get(key)

    if record.get("status") != 200 or type(value) is not bool:
        return "Unknown"

    return "Passed" if value is expected else "Failed"


def license_result(record):
    if record.get("status") == 404:
        return "Failed"

    if record.get("status") != 200:
        return "Unknown"

    license_data = record.get("payload", {}).get("license")

    if not isinstance(license_data, dict):
        return "Unknown"

    identifier = license_data.get("spdx_id")

    if not isinstance(identifier, str) or not identifier.strip():
        return "Unknown"

    return "Failed" if identifier == "NOASSERTION" else "Passed"


def build_log(snapshot):
    repo = snapshot["repository"]
    branch = snapshot["branch"]
    license_record = snapshot["license"]

    checks = [
        ("PUBLIC", "Public repository",
         boolean_result(repo, "private", False), repo),
        ("ISSUES", "Issue tracking",
         boolean_result(repo, "has_issues", True), repo),
        ("LICENSE", "License detection",
         license_result(license_record), license_record),
        ("BRANCH", "Branch protection",
         boolean_result(branch, "protected", True), branch),
    ]

    now = datetime.now(timezone.utc).isoformat()
    evaluations = []

    for cid, name, result, record in checks:
        evaluations.append({
            "name": name,
            "control": {
                "reference-id": "SMRITI-CONTROLS",
                "entry-id": cid,
            },
            "result": result,
            "message": name + ": " + result,
            "assessment-logs": [{
                "requirement": {"entry-id": cid + ".01"},
                "description": name,
                "result": result,
                "message": name + ": " + result,
                "applicability": ["repository"],
                "steps": ["Inspect minimized GitHub API evidence"],
                "steps-executed": 1,
                "start": now,
                "evidence": [{
                    "id": "EV-" + cid,
                    "type": "api-response",
                    "collected-at": record["collected-at"],
                    "source": {
                        "reference-id": "github-api",
                        "coordinate": record["coordinate"],
                    },
                    "payload": {
                        "status": record["status"],
                        **record["payload"],
                    },
                }],
            }],
        })

    results = {item["result"] for item in evaluations}

    if "Failed" in results:
        overall = "Failed"
    elif "Unknown" in results:
        overall = "Unknown"
    else:
        overall = "Passed"

    return {
        "metadata": {
            "id": "SMRITI-EVAL-" + uuid4().hex,
            "type": "EvaluationLog",
            "gemara-version": "1.6.0",
            "version": "1.0.0",
            "description": "Assessment using development schema 879a71c",
            "author": {
                "id": "local-evaluator",
                "name": "Python Evaluator",
                "type": "Software",
            },
            "mapping-references": [
                {
                    "id": "SMRITI-CONTROLS",
                    "title": "Smriti Repository Controls",
                    "version": "1.0.0",
                },
                {
                    "id": "github-api",
                    "title": "GitHub REST API",
                    "version": "2022-11-28",
                    "url": "https://api.github.com",
                },
            ],
        },
        "target": {
            "id": "smriti",
            "name": "Smriti",
            "type": "Software",
        },
        "result": overall,
        "evaluations": evaluations,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    with args.snapshot.open() as stream:
        log = build_log(json.load(stream))

    with args.output.open("x") as stream:
        json.dump(log, stream, indent=2)

    for item in log["evaluations"]:
        print(item["name"], item["result"])


if __name__ == "__main__":
    main()
