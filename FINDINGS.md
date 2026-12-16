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
