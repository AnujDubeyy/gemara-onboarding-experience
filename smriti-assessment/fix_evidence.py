import json
from pathlib import Path
from datetime import datetime, timezone

def timestamp(filename):
    return datetime.fromtimestamp(
        Path(filename).stat().st_mtime,
        timezone.utc
    ).isoformat()

files = {
    "PUBLIC": "evidence.json",
    "ISSUES": "evidence.json",
    "LICENSE": "license-evidence.json",
    "BRANCH": "branch-evidence.json"
}

endpoints = {
    "PUBLIC": "/repos/AnujDubeyy/Smriti",
    "ISSUES": "/repos/AnujDubeyy/Smriti",
    "LICENSE": "/repos/AnujDubeyy/Smriti/license",
    "BRANCH": "/repos/AnujDubeyy/Smriti/branches/main"
}

path = Path("evaluation-log.json")
log = json.loads(path.read_text())

log["metadata"]["mapping-references"] = [
    {
        "id": "SMRITI-CONTROLS",
        "title": "Smriti Repository Controls",
        "version": "1.0.0"
    },
    {
        "id": "github-api",
        "title": "GitHub REST API",
        "version": "2022-11-28",
        "url": "https://api.github.com"
    }
]

for evaluation in log["evaluations"]:
    cid = evaluation["control"]["entry-id"]

    for assessment in evaluation["assessment-logs"]:
        for evidence in assessment["evidence"]:
            evidence["collected-at"] = timestamp(files[cid])
            evidence["description"] = (
                "Collection time estimated from local file modification time."
            )
            evidence["source"] = {
                "reference-id": "github-api",
                "coordinate": endpoints[cid]
            }

path.write_text(json.dumps(log, indent=2))

print("Evaluation evidence updated.")

