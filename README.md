# Gemara Onboarding Experience

An independent exploration of OpenSSF Gemara through practical implementation, schema validation and documentation feedback.

This repository documents the onboarding experience, schema
compatibility findings and an evidence-driven repository
governance assessment of an existing GitHub repository.

## Assessment Target

[Reference repository](https://github.com/AnujDubeyy/Smriti)

| Check | Initial result | Follow-up |
|---|---|---|
| Public repository | Passed | Not reassessed |
| Issue tracking | Passed | Not reassessed |
| License detection | Failed | Unresolved |
| Basic branch protection | Failed | Protected flag verified |

## Architecture

GitHub REST API -> Evidence Collection -> Python Assessment
-> EvaluationLog -> Manual Enforcement -> EnforcementLog
-> AuditLog

## Development Environment

- EndeavourOS Linux
- Python 3.14.10
- Go 1.27.4
- CUE 0.18.0
- Gemara release explored: v1.6.0
- Development schema: 879a71c

## Setup and Validation

Install Go, Python and Git before running these commands.

    go install cuelang.org/go/cmd/cue@v0.18.0
    export PATH="$(go env GOPATH)/bin:$PATH"

    git clone https://github.com/gemaraproj/gemara.git ../gemara
    git -C ../gemara checkout --detach 879a71c11046acd87db13dc9e98db5a1d29d06fd

    ./validate.sh ../gemara

## Python Unit Tests

    python -m unittest discover -s tests -v

Tests use synthetic fixtures rather than historical evidence.

## Run a Fresh Assessment

    mkdir -p runs
    python smriti-assessment/collect_evidence.py runs/snapshot.json
    python smriti-assessment/generate_log.py runs/snapshot.json runs/evaluation.json

Validate the newly generated report:

    REPORT="$(pwd)/runs/evaluation.json"
    (cd ../gemara && cue vet -c -d '#EvaluationLog' . "$REPORT")

Use new filenames for subsequent runs. The scripts refuse
to overwrite existing output files.

## Historical Artifacts

The original onboarding exercise successfully validated:

- ControlCatalog
- Policy
- EvaluationLog
- EnforcementLog
- AuditLog

The historical artifacts are preserved separately from new
assessment runs.

## Documentation

- [Onboarding journal](ONBOARDING.md)
- [Technical findings](FINDINGS.md)
- [Tutorial sources](TUTORIALS.md)

## Limitations

- Custom demonstration controls, not a complete OSPS assessment.
- Historical evidence timestamps are approximate.
- The enforcement window bounds evidence observations rather
  than recording the exact action duration.
- Basic branch protection does not establish mandatory review.
- License detection does not establish legal licensing status.
- Historical raw API responses are excluded.
- Historical metadata retains the original 1.6.0 version value,
  although the custom artifacts were validated against the
  development schema.
- Individual schema validation does not establish complete
  cross-artifact consistency.
- This is a self-assessment, not an independent security audit.
- No upstream issues or pull requests were submitted.

## Author

Anuj Dubey

https://github.com/AnujDubeyy

## Contributing Back

This repository records the experience of approaching Gemara
as a new user, with particular attention to documentation
clarity, schema compatibility and reproducibility.

The intention is to identify onboarding friction, provide
reproducible findings and explore improvements that could
make Gemara easier to adopt for future users and contributors.

Feedback, corrections and suggestions are welcome.
