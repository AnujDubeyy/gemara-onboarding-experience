# Gemara Onboarding Experience

Exploring Gemara through documentation walkthroughs,
schema validation and an evidence-driven governance assessment.

## Onboarding Findings

| ID | Observation | Classification |
|---|---|---|
| F01 | Guidance Catalog module version argument | Historical onboarding friction |
| F02 | Policy contacts and stakeholder representation | Schema compatibility |
| F03 | Assessment requirement modifications | Schema compatibility |

Detailed reproduction steps, observed errors and suggested
improvements are available in [FINDINGS.md](FINDINGS.md).

## Practical Assessment

[Reference repository](https://github.com/AnujDubeyy/Smriti)

| Check | Initial result | Follow-up |
|---|---|---|
| Public repository | Passed | Passed |
| Issue tracking | Passed | Passed |
| License detection | Not detected | Not detected |
| Basic branch protection | Failed | Passed |

## Architecture

GitHub REST API → Evidence Collection → Python Assessment
→ EvaluationLog → EnforcementLog → AuditLog

## Validation

- Python unit tests
- CUE schema validation
- Automated GitHub Actions workflow
- Historical and newly generated assessment reports

## Reproduce

Requirements: Git, Python, Go and CUE v0.18.0.

    go install cuelang.org/go/cmd/cue@v0.18.0
    export PATH="$(go env GOPATH)/bin:$PATH"

    git clone https://github.com/gemaraproj/gemara.git ../gemara
    git -C ../gemara checkout --detach 879a71c11046acd87db13dc9e98db5a1d29d06fd

    ./validate.sh ../gemara
    python -m unittest discover -s tests -v

## Generate a Fresh Evaluation

    mkdir -p runs
    RUN_ID=$(date -u +%Y%m%dT%H%M%SZ)

    python smriti-assessment/collect_evidence.py "runs/$RUN_ID-snapshot.json"

    python smriti-assessment/generate_log.py "runs/$RUN_ID-snapshot.json" "runs/$RUN_ID-evaluation.json"

    REPORT="$(pwd)/runs/$RUN_ID-evaluation.json"
    (cd ../gemara && cue vet -c -d '#EvaluationLog' . "$REPORT")

New reports do not overwrite historical assessment artifacts.

## Documentation

- [Onboarding journal](ONBOARDING.md)
- [Friction log and recommendations](FINDINGS.md)
- [Tutorial sources](TUTORIALS.md)

## Scope

The assessment uses custom demonstration controls.
Historical evidence timestamps are approximate.
Custom artifacts were validated against development commit
879a71c; tutorial examples use the published v1.6.0 schema.
Basic branch protection does not imply mandatory code review.
Individual schema validation does not establish complete
cross-artifact consistency.

Feedback and corrections are welcome.
