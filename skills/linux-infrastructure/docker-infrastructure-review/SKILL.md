---
name: docker-infrastructure-review
description: >-
  Review Dockerfiles and Compose configurations for maintainability, reproducibility, and defensive container configuration. Use when the user asks for a container build or deployment configuration review. Do not deploy containers, pull untrusted images, or change production services without approval.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Docker Infrastructure Review

## Purpose

Identify container configuration risks and operational weaknesses while preserving the intended application behavior.

## When to Use

Activate this skill when the user asks for work matching this scope: Review Dockerfiles and Compose configurations for maintainability, reproducibility, and defensive container configuration. Use when the user asks for a container build or deployment configuration review. Do not deploy containers, pull untrusted images, or change production services without approval.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Dockerfile, Compose files, image references, build context, runtime needs, deployment environment, and user’s review goals.

## Workflow

1. **Inventory configuration.** Locate Dockerfiles, Compose files, ignore files, entrypoints, build arguments, volumes, networks, and health checks.
2. **Review image provenance.** Check image tags, digest pinning where appropriate, base-image lifecycle evidence, and unnecessary image layers.
3. **Review build context.** Inspect `.dockerignore`, copied files, build secrets handling, and accidental inclusion of local credentials or development artifacts.
4. **Review runtime privileges.** Check user identity, privileged mode, added capabilities, host mounts, socket mounts, exposed ports, and read-only filesystem options.
5. **Review operations.** Evaluate health checks, restart policy, resource constraints, logging, signal handling, and persistence requirements.
6. **Check service relationships.** Review networks, dependencies, environment variables, and secret injection patterns without displaying secret values.
7. **Recommend changes.** Prioritize risk reduction and explain compatibility trade-offs. Avoid one-size-fits-all settings.
8. **Verify when authorized.** Run config validation or builds only with approval and safe access to the environment. Report the exact command and result.

## Decision Rules

- Do not assume a container is isolated if it mounts host paths or privileged resources.
- Do not claim an image is safe solely because it comes from a registry.
- Do not print values of environment variables likely to contain secrets.
- Do not change image versions without checking compatibility needs.

## Safety and Boundaries

Review supplied configuration first. Do not run unknown images, mount sensitive host paths, or deploy to production without explicit authorization.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Summarize architecture, findings by severity, affected file/setting, evidence, operational impact, suggested configuration direction, verification, and trade-offs.

## Examples

### Example request

> “Review my Dockerfile and Compose configuration for unnecessary privileges, exposed secrets, and reliability issues. Do not deploy anything.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Configuration review cannot establish image integrity or runtime behavior. Registry, host, and orchestration settings may be outside the supplied scope.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
