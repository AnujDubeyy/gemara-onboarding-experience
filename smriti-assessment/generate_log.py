import json
from datetime import datetime, timezone

repo = json.load(open("evidence.json"))
branch = json.load(open("branch-evidence.json"))
license_data = json.load(open("license-evidence.json"))

checks = [
    ("PUBLIC", "Public repository",
     repo.get("private") is False, {"private": repo.get("private")}),
    ("ISSUES", "Issue tracking",
     repo.get("has_issues") is True, {"has_issues": repo.get("has_issues")}),
    ("LICENSE", "License detection",
     "license" in license_data, license_data),
    ("BRANCH", "Branch protection",
     branch.get("protected") is True, {"protected": branch.get("protected")})
]

for cid, name, passed, evidence in checks:
    print(cid, name, "Passed" if passed else "Failed")


evaluations = []
now = datetime.now(timezone.utc).isoformat()

for cid, name, passed, evidence in checks:
    result = "Passed" if passed else "Failed"

    evaluations.append({
        "name": name,
        "control": {
            "reference-id": "SMRITI-CONTROLS",
            "entry-id": cid
        },
        "result": result,
        "message": name + ": " + result,
        "assessment-logs": [{
            "requirement": {
                "entry-id": cid + ".01"
            },
            "description": name,
            "result": result,
            "message": name + ": " + result,
            "applicability": ["repository"],
            "steps": ["Inspect saved GitHub API response"],
            "steps-executed": 1,
            "start": now,
            "evidence": [{
                "id": "EV-" + cid,
                "type": "api-response",
                "collected-at": now,
                "payload": evidence
            }]
        }]
    })

log = {
    "metadata": {
        "id": "SMRITI-EVAL",
        "type": "EvaluationLog",
        "gemara-version": "1.6.0",
        "version": "1.0.0",
        "description": "Smriti repository assessment",
        "author": {
            "id": "local-evaluator",
            "name": "Python Evaluator",
            "type": "Software"
        }
    },
    "target": {
        "id": "smriti",
        "name": "Smriti",
        "type": "Software"
    },
    "result": "Passed" if all(c[2] for c in checks) else "Failed",
    "evaluations": evaluations
}

with open("evaluation-log.json", "w") as f:
    json.dump(log, f, indent=2)
