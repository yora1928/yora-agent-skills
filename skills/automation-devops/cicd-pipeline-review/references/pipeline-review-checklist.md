# CI/CD Defensive Review Checklist

- Trigger conditions: can untrusted contributions enter privileged jobs?
- Permissions: are token permissions limited to the required scope?
- Third-party actions: are references pinned to trusted immutable revisions where practical?
- Inputs: are event fields treated as untrusted data rather than interpolated into shell code?
- Secrets: are values unavailable to untrusted jobs and excluded from logs/artifacts?
- Artifacts: are build outputs associated with a trusted source and workflow run?
- Deployment: are environment approvals, branch protections, and rollback procedures documented?
- Reproducibility: are runtime and dependencies sufficiently specified?

Review repository and organization settings separately; workflow YAML does not show every control.
