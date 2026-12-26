---
name: server-health-auditor
description: >-
  Review supplied Linux server health information such as CPU, memory, storage, services, processes, and system logs. Use when the user requests a read-only server health check or diagnostic summary. Do not change services, firewall rules, storage, or system configuration without explicit approval.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Server Health Auditor

## Purpose

Create a practical snapshot of server condition, resource pressure, and operational risks using read-only evidence.

## When to Use

Activate this skill when the user asks for work matching this scope: Review supplied Linux server health information such as CPU, memory, storage, services, processes, and system logs. Use when the user requests a read-only server health check or diagnostic summary. Do not change services, firewall rules, storage, or system configuration without explicit approval.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Server or environment description; supplied command output or authorized read-only access; distribution and version; expected workload; observation time.

## Workflow

1. **Confirm environment.** Identify host versus container/VM context, distribution, uptime, and available privileges. Note when output may represent host-level rather than container-level resources.
2. **Review compute.** Inspect CPU load, core visibility, process usage, and throttling or quota information when available.
3. **Review memory.** Inspect total/available memory, swap use, and relevant container memory limits. Do not equate cache with unavailable memory.
4. **Review storage.** Inspect filesystem capacity, inode use, mount options, and disk visibility. Distinguish mounted filesystems from block devices merely listed.
5. **Review services and logs.** Check only relevant service status and recent error summaries. Avoid dumping secrets or full environment variables.
6. **Assess constraints.** Identify permission restrictions, container limits, read-only mounts, and missing kernel capabilities that affect feasibility.
7. **Prioritize findings.** Separate immediate pressure, configuration concern, and informational observation. Compare against workload expectations when supplied.
8. **Recommend next steps.** Suggest low-risk read-only checks first. Ask before restarting services, changing config, resizing disks, or altering network policy.

## Decision Rules

- Do not diagnose a host from container-visible values alone.
- Do not call a disk healthy based only on free space output.
- Do not expose command output containing tokens, passwords, or private addresses unnecessarily.
- Record the timestamp and source of measurements.

## Safety and Boundaries

Read-only inspection by default. Do not run destructive commands, change service state, edit system files, or access unrelated users’ data without explicit authorization.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Return environment context, CPU, memory, storage, services/logs, platform constraints, prioritized findings, recommended safe checks, and data gaps.

## Examples

### Example request

> “Review these Linux and container resource outputs. Explain what the container can actually use and identify any constraints without changing the server.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

A single snapshot does not establish long-term capacity or performance. Monitoring over time and workload baselines may be required.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
