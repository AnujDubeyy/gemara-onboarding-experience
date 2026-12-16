# Onboarding Findings

Date: December 16, 2026
CUE: v0.18.0
Gemara release: v1.6.0
Development commit: 879a71c

## F01: Guidance Catalog Version Argument

The tutorial command using @v1 returned an invalid
version argument error.

Replacing @v1 with @v1.6.0 resolved the issue.

Status: Reproduced during onboarding.
Current guidance appears to use the explicit release version.
No upstream PR proposed.

## F02: Policy Contacts Compatibility

The published Policy example uses contact objects.
The development schema expects role identifiers
and stakeholder definitions.

Published v1.6.0: PASS
Development commit 879a71c: FAIL

Suggestion: Provide version-specific migration guidance.

## F03: Assessment Requirement Modifications

The assessment-requirement-modifications field is accepted
by v1.6.0 but rejected by development commit 879a71c.

Suggestion: Document the replacement mechanism and migration path.

## Classification

F02 and F03 are verified schema compatibility differences,
not confirmed documentation defects.

No upstream issues or pull requests were submitted.

## Reproduction Commands

### F01

    cue vet -c -d '#GuidanceCatalog' github.com/gemaraproj/gemara@v1 your-guidance.yaml

Observed: invalid version argument.

    cue vet -c -d '#GuidanceCatalog' github.com/gemaraproj/gemara@v1.6.0 your-guidance.yaml

Observed: successful validation.

Related issue:
https://github.com/gemaraproj/website/issues/93

The related issue describes a guide already using v1.6.0.
This is therefore retained as a historical onboarding finding.

### F02 and F03

    cue vet -c -d '#Policy' github.com/gemaraproj/gemara@v1.6.0 your-policy.yaml

Observed exit code: 0.

    POLICY="$(pwd)/your-policy.yaml"
    (cd ../gemara && cue vet -c -d '#Policy' . "$POLICY")

Observed exit code at development commit 879a71c: 1.

Representative errors:

    contacts.accountable.0: conflicting values ... and string
    contacts.responsible.0: conflicting values ... and string
    stakeholders.parties.0.id: incomplete value string
    imports.catalogs.0."assessment-requirement-modifications": field not allowed

These are version compatibility observations, not confirmed
defects in the pinned release documentation.
