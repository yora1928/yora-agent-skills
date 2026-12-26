---
name: linux-network-diagnostics
description: >-
  Diagnose Linux connectivity using supplied or authorized read-only interface, route, DNS, and socket information. Use when the user reports network, name-resolution, or routing problems. Do not change firewall, routes, interfaces, or network services without explicit approval.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Linux Network Diagnostics

## Purpose

Narrow down whether a network issue is local-interface, routing, DNS, service-listening, or upstream related using a structured evidence chain.

## When to Use

Activate this skill when the user asks for work matching this scope: Diagnose Linux connectivity using supplied or authorized read-only interface, route, DNS, and socket information. Use when the user reports network, name-resolution, or routing problems. Do not change firewall, routes, interfaces, or network services without explicit approval.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Linux host/container context; symptom and affected destination; interface/route/DNS outputs; timestamps; expected network topology if known.

## Workflow

1. **Define symptom.** Record what fails, from where, to where, protocol/port if known, when it began, and whether the failure is consistent.
2. **Check interface state.** Review address assignment, link state, interface counters, and namespace/container boundaries.
3. **Check routes.** Inspect default and specific routes. Verify the chosen route and source address against the intended network.
4. **Check DNS.** Review resolver configuration and compare name resolution with a known expected address when supplied. Distinguish resolver failure from connection failure.
5. **Check local service.** If diagnosing a service, inspect whether it is listening on the expected address and port using read-only information.
6. **Compare reachability layers.** Use already supplied ping, trace, or connection output cautiously. A blocked ICMP response does not prove the host is unreachable.
7. **Identify control limits.** Check whether container permissions, missing capabilities, read-only config, or provider policy prevent a proposed operation.
8. **Recommend next step.** Choose the least invasive test that separates remaining hypotheses. Ask before changing network state.

## Decision Rules

- Do not infer routing behavior from interface addresses alone.
- Do not treat failed ICMP as proof that TCP/UDP is unavailable.
- Do not suggest disabling the firewall as a default fix.
- Differentiate host networking from container networking.

## Safety and Boundaries

Use read-only diagnostics by default. Do not alter routes, firewall rules, interfaces, VPNs, or DNS settings without explicit approval and a rollback plan.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Provide symptom summary, topology assumptions, observations by layer, leading hypotheses, next discriminating read-only test, and safe remediation options.

## Examples

### Example request

> “This Linux container can resolve DNS but cannot reach one internal service. Analyze these interface, route, and socket outputs.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Network path visibility may be restricted by namespaces, provider firewalls, NAT, or missing permissions.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
