---
name: secure-code-audit
description: >-
  Review supplied source code and configuration for common defensive security weaknesses and explain evidence-based mitigations. Use when the user requests a security-focused code review of code they own or are authorized to assess. Do not use for exploitation, credential validation, or testing systems without permission.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Secure Code Audit

## Purpose

Identify security-relevant design and implementation risks in the inspected code, prioritizing concrete evidence and safe remediation.

## When to Use

Activate this skill when the user asks for work matching this scope: Review supplied source code and configuration for common defensive security weaknesses and explain evidence-based mitigations. Use when the user requests a security-focused code review of code they own or are authorized to assess. Do not use for exploitation, credential validation, or testing systems without permission.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Authorized repository or files; application context; trust boundaries; data sensitivity; framework and deployment assumptions; requested audit scope.

## Workflow

1. **Confirm scope.** Identify assets, code paths, trust boundaries, and authorization. If ownership or scope is unclear, limit work to supplied code and ask before external testing.
2. **Map sensitive flows.** Locate authentication, authorization, input handling, data access, serialization, file handling, cryptography, and logging.
3. **Review risk areas.** Check validation, access control, secrets handling, error disclosure, unsafe deserialization, injection-prone construction, insecure defaults, and dependency usage.
4. **Trace evidence.** For each candidate finding, identify the exact file and code path. Explain preconditions and plausible impact without demonstrating an exploit.
5. **Assess severity.** Use contextual severity: exploitability, exposure, data impact, and compensating controls. Mark uncertain items as needs-verification.
6. **Recommend remediation.** Offer minimal defensive changes and relevant tests. Do not silently edit or deploy fixes.
7. **Verify scope.** Re-check the changed code or tests only if requested and available; list areas not inspected.

## Decision Rules

- Report a weakness only when code evidence supports it.
- Do not label every use of a risky API as exploitable without tracing controllable input and context.
- Do not include exploit payloads, bypass procedures, or instructions for unauthorized access.
- Separate source-code findings from deployment assumptions.

## Safety and Boundaries

Authorized defensive review only. Do not attempt access to live systems, evade controls, extract data, or run intrusive tests. Mask tokens and personal information in evidence.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Return an executive summary, scope, findings ordered by severity (title, location, evidence, impact, confidence, remediation), verification performed, and limitations.

## Examples

### Example request

> “Review these authentication and file-upload handlers for security weaknesses. Only inspect the supplied repository and provide fixes, not exploit steps.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Static review cannot confirm runtime exploitability or deployment controls. A qualified security review may require additional authorized testing.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
