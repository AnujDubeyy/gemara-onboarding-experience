# Gemara Onboarding Experience

A practical exploration of OpenSSF Gemara's GRC model,
developed while preparing for the LFX Winter 2027 mentorship.

## Objectives

- Explore Gemara's seven-layer architecture.
- Validate documentation examples using CUE.
- Apply Gemara to a real software project.
- Identify and document onboarding friction.

## Practical Implementation

Target: https://github.com/AnujDubeyy/Smriti

Repository evidence was collected using the GitHub REST API
and evaluated using Python.

| Check | Initial | After remediation |
|---|---|---|
| Public repository | Passed | Unchanged |
| Issue tracking | Passed | Unchanged |
| License detection | Failed | Unresolved |
| Branch protection | Failed | Passed |

## Validation Results

All five artifacts passed individual CUE schema validation:

- ControlCatalog
- Policy
- EvaluationLog
- EnforcementLog
- AuditLog

## Environment

- EndeavourOS Linux
- Python 3.14.10
- Go 1.27.4
- CUE 0.18.0
- Gemara development commit: 879a71c

## Reproduce

Clone the Gemara specifications repository, checkout commit
879a71c and run the validation script against it.

## Limitations

This is a demonstration using custom controls, not a complete
security audit or OSPS Baseline assessment. Evidence timestamps
are approximate. Cross-artifact consistency has not been
automatically verified.

## Author

Anuj Dubey
https://github.com/AnujDubeyy
