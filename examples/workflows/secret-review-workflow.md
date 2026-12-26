# Example Workflow: Local Secret Exposure Review

## User request

> Review this local project before I publish it. Check tracked files for likely credentials and show masked evidence only. Do not contact external services or modify files.

## Expected sequence

1. Confirm the repository path and that it is the intended local project.
2. Inspect tracked-file scope and state whether Git history is included.
3. Search for secret-like patterns without printing complete values.
4. Review likely matches and classify examples/placeholders as possible false positives.
5. Report file path, line, category, masked evidence, and confidence.
6. Recommend owner-led rotation for any credential confirmed to have been exposed.

## Expected report shape

- Scope and exclusions
- Method and limitations
- Findings (masked)
- False-positive notes
- Recommended owner actions

No secret value is validated, transmitted, or reproduced.
