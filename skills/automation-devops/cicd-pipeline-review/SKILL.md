---
name: cicd-pipeline-review
description: >-
  Review CI/CD workflow definitions for reliability, permissions, secret handling, dependency pinning, and release safety. Use when the user asks to assess GitHub Actions or another supplied pipeline configuration. Do not trigger deployments or access repository secrets without explicit authorization.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# CI/CD Pipeline Review

## Purpose

Improve pipeline security and reliability by identifying configuration-level risks and proposing minimal, reviewable changes.

## When to Use

Activate this skill when the user asks for work matching this scope: Review CI/CD workflow definitions for reliability, permissions, secret handling, dependency pinning, and release safety. Use when the user asks to assess GitHub Actions or another supplied pipeline configuration. Do not trigger deployments or access repository secrets without explicit authorization.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Workflow YAML and related scripts; repository event model; required permissions; release/deployment expectations; runner and secret constraints.

## Workflow

1. **Map pipeline triggers.** Identify push, pull-request, tag, schedule, and manual triggers. Determine which events can reach privileged jobs.
2. **Review permissions.** Inspect workflow and job-level token permissions. Recommend least privilege and separate untrusted pull-request validation from privileged release tasks.
3. **Review untrusted input.** Check whether branch names, titles, issue content, artifacts, or pull-request data are interpolated into shell commands or privileged contexts.
4. **Review dependencies.** Inspect action references, reusable workflows, package installs, and third-party scripts. Note mutable tags and recommend trusted pinning practices.
5. **Review secrets.** Check exposure paths, masking expectations, fork behavior, logs, artifacts, and environment protection. Never request or print secret values.
6. **Review deployment gates.** Check approval requirements, environment protection, branch/tag conditions, artifact provenance, and rollback expectations.
7. **Test logic conceptually.** Trace conditions and job dependencies. If tools are available and authorized, run YAML or workflow validation without triggering deployment.
8. **Report remediation.** Prioritize changes and show minimal YAML examples with placeholders, not real credentials.

## Decision Rules

- A workflow file review does not prove runner isolation or organization settings.
- Do not put untrusted pull-request content into privileged shell contexts.
- Do not use broad write permissions when narrower permissions suffice.
- Do not claim a pipeline is secure solely because secrets are stored in a secret manager.

## Safety and Boundaries

Do not trigger workflows, publish releases, deploy, or read secret values without explicit authorization. Use placeholders in examples.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Provide trigger map, permissions review, untrusted-input review, dependency and secret-handling findings, deployment controls, proposed diffs, and limitations.

## Examples

### Example request

> “Review these GitHub Actions workflows for excessive token permissions and unsafe pull-request handling. Do not run or deploy them.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Actual behavior depends on repository settings, organization policies, runner configuration, and external actions not visible in the workflow files.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
