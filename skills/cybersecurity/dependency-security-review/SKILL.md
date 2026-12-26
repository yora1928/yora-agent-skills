---
name: dependency-security-review
description: >-
  Review project dependency manifests and lockfiles for outdated packages, known advisories, unsupported versions, and supply-chain concerns. Use when the user requests a dependency risk review or pre-release check. Do not claim a vulnerability without matching package identity and advisory evidence.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Dependency Security Review

## Purpose

Identify dependency risks with precise package/version evidence and a safe, reproducible remediation path.

## When to Use

Activate this skill when the user asks for work matching this scope: Review project dependency manifests and lockfiles for outdated packages, known advisories, unsupported versions, and supply-chain concerns. Use when the user requests a dependency risk review or pre-release check. Do not claim a vulnerability without matching package identity and advisory evidence.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Authorized repository; manifests and lockfiles; ecosystem/package manager; target runtime; optional advisory output from a trusted source.

## Workflow

1. **Inventory dependencies.** Identify direct and transitive dependencies from manifests and lockfiles. Record ecosystem, package name, resolved version, and dependency scope.
2. **Confirm identity.** Normalize package names using ecosystem rules and avoid confusing similarly named packages or forks.
3. **Check lifecycle.** Identify unsupported runtimes and packages using project metadata or authoritative release information when available.
4. **Match advisories.** For each advisory, verify ecosystem, package identifier, affected version range, fixed version, and publication status from a trustworthy source.
5. **Assess exposure.** Determine whether the dependency is used in production, development, build, or test paths. Do not infer reachability without code evidence.
6. **Recommend remediation.** Prefer the smallest safe fixed-version update, compatibility testing, or removal of unused packages. Explain breaking-change risk.
7. **Verify proposed change.** If authorized, update manifests/lockfiles and run relevant tests; otherwise provide commands as suggestions only.
8. **Report.** Separate confirmed advisories, lifecycle concerns, and general maintenance suggestions.

## Decision Rules

- A package being old does not by itself mean it is vulnerable.
- Do not claim an advisory applies without a version-range match.
- Do not invent CVE identifiers, fixed versions, or severity scores.
- Record advisory source and checked date when external data is used.

## Safety and Boundaries

Do not install or execute untrusted packages as part of review. Do not upload private manifests or source to external services without approval. Ask before changing dependency files.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Provide inventory scope, confirmed advisory table, unverified concerns, package usage context, recommended update path, test plan, source references, and checked date.

## Examples

### Example request

> “Review the dependencies in these manifest and lock files. Distinguish confirmed advisories from packages that are merely outdated.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Advisory databases can lag or disagree. Static dependency inventory does not prove whether vulnerable code paths are reachable.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
