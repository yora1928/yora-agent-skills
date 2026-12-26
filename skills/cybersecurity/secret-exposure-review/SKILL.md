---
name: secret-exposure-review
description: >-
  Inspect an authorized local repository for accidentally committed API keys, tokens, passwords, and private-key material, then report masked evidence and remediation. Use before a release or when the user asks to review a repository for exposed secrets. Do not validate whether a secret is live or scan systems the user does not own.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Secret Exposure Review

## Purpose

Find likely secret-like values in repository content and history where available, minimize exposure in output, and guide safe rotation and cleanup.

## When to Use

Activate this skill when the user asks for work matching this scope: Inspect an authorized local repository for accidentally committed API keys, tokens, passwords, and private-key material, then report masked evidence and remediation. Use before a release or when the user asks to review a repository for exposed secrets. Do not validate whether a secret is live or scan systems the user does not own.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Authorized local repository path; requested scope (working tree, selected files, or Git history); exclusions; permission to read repository files.

## Workflow

1. **Confirm local scope.** Resolve the repository root and ensure the requested path is inside it. Do not expand to unrelated directories or remote services.
2. **Identify scan surface.** List tracked and untracked files, file types, and explicit exclusions. Avoid binary and oversized files unless a safe scanner supports them.
3. **Search patterns.** Use local pattern matching for common credential formats and high-entropy candidates. Treat matches as candidates, not proof that a value is valid.
4. **Reduce false positives.** Inspect surrounding key names and context without copying full values. Exclude obvious examples, fixtures, placeholders, and generated artifacts when justified.
5. **Mask evidence.** Show only file path, line number, pattern category, and a short masked fragment. Never print complete values.
6. **Assess exposure scope.** Distinguish current working tree from Git history. Do not contact providers or attempt to authenticate with discovered values.
7. **Recommend response.** Advise the owner to revoke/rotate a confirmed exposed credential through its provider, remove it from active use, and follow repository history-cleanup procedures with care.
8. **Verify cleanup.** If the user authorizes changes, verify only the specified local files and confirm that the candidate no longer appears in the scanned scope.

## Decision Rules

- A pattern match is not proof that a credential is active.
- Never test, redeem, or authenticate with discovered credentials.
- Do not print or store raw secret values in reports.
- Do not upload repository content to external scanning services unless the user explicitly authorizes that data transfer.
- Be clear whether Git history was included.

## Safety and Boundaries

Local, authorized, defensive review only. Do not scan third-party repositories or remote infrastructure without authorization. Do not include raw secret material in chat, reports, command output, or logs.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Provide scope and exclusions, scan method, findings with severity/category/path/line/masked evidence/confidence, false-positive notes, remediation steps, and unscanned areas. State explicitly that live validity was not checked.

## Examples

### Example request

> “Review this local project before publishing it. Check tracked files for likely credentials and show only masked evidence; do not contact any external service.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Pattern matching can miss novel formats and produce false positives. A clean result does not prove that no secret was ever exposed elsewhere.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
