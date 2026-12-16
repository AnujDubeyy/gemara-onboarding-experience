# Onboarding Friction Log

## Environment

- Date: December 16, 2026
- CUE: v0.18.0
- Published schema: v1.6.0
- Development commit: 879a71c

## F01: Guidance Catalog Module Version Argument

Severity: Low
Classification: Historical onboarding friction

### Expected behaviour

The documented command loads the schema and validates
the Guidance Catalog.

### Reproduction

    cue vet -c -d '#GuidanceCatalog' github.com/gemaraproj/gemara@v1 your-guidance.yaml

### Actual behaviour

The module version argument is rejected.

### Workaround

    cue vet -c -d '#GuidanceCatalog' github.com/gemaraproj/gemara@v1.6.0 your-guidance.yaml

Observed result: exit code 0.

### Impact

A newcomer may incorrectly assume that the YAML artifact
or local CUE installation is invalid.

### Recommendation

Use explicit compatible module versions in examples.

### Related discussion

https://github.com/gemaraproj/website/issues/93

The related issue describes documentation already using
v1.6.0. This observation is retained as historical friction.

---

## F02: Policy Contacts and Stakeholders

Severity: Medium for users testing development schemas
Classification: Version compatibility

### Expected behaviour

The published Policy example validates against its
specified release schema.

### Reproduction

    cue vet -c -d '#Policy' github.com/gemaraproj/gemara@v1.6.0 your-policy.yaml

Observed result: exit code 0.

    POLICY="$(pwd)/your-policy.yaml"
    (cd ../gemara && cue vet -c -d '#Policy' . "$POLICY")

Observed result at development commit 879a71c: exit code 1.

### Actual behaviour

Representative validation errors:

    contacts.accountable.0: conflicting values ... and string
    contacts.responsible.0: conflicting values ... and string
    stakeholders.parties.0.id: incomplete value string

The published example uses contact objects, while the
development schema expects role identifiers and stakeholder
definitions.

### Workaround

Use the published schema for release-specific examples,
or migrate contacts to stakeholder-based role references.

A working development-schema example is available in
smriti-assessment/policy.yaml.

### Recommendation

Provide side-by-side migration examples and explain the
relationship between parties, roles and assignments.

---

## F03: Assessment Requirement Modifications

Severity: Medium for users migrating existing policies
Classification: Version compatibility

### Reproduction

Use the same Policy validation commands described in F02.

### Actual behaviour

    imports.catalogs.0."assessment-requirement-modifications": field not allowed

The field is accepted by v1.6.0 but rejected by the
development schema.

### Impact

Existing policy examples cannot be reused unchanged
when testing this development snapshot.

### Workaround

Validate existing release artifacts against their
corresponding published schema.

### Recommendation

Document the intended migration mechanism with examples
showing how equivalent policy requirements should be expressed.

## Conclusion

F02 and F03 demonstrate compatibility differences between
released and development schemas, rather than confirmed
defects in the published release documentation.
