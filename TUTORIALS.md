# Tutorial Sources

The following YAML files reproduce examples from the official
OpenSSF Gemara documentation.

They are retained for reproducibility and are not presented
as original work.

| File | Source |
|---|---|
| my-catalog.yaml | https://gemara.openssf.org/tutorials/first-control-catalog/ |
| your-guidance.yaml | https://gemara.openssf.org/tutorials/guidance/guidance-guide |
| your-policy.yaml | https://gemara.openssf.org/how-to/policy/ |

## Release-Specific Validation

    cue vet -c -d '#ControlCatalog' github.com/gemaraproj/gemara@v1.6.0 my-catalog.yaml

    cue vet -c -d '#GuidanceCatalog' github.com/gemaraproj/gemara@v1.6.0 your-guidance.yaml

    cue vet -c -d '#Policy' github.com/gemaraproj/gemara@v1.6.0 your-policy.yaml

The documentation may have changed since the original exercise.
Source material remains attributable to its respective authors.
Example-specific licensing has not been independently verified.
