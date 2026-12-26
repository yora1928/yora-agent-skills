---
name: web-security-assessment
description: >-
  Assess supplied web response headers, cookie attributes, TLS/certificate details, and configuration evidence for defensive security improvements. Use when the user requests a review of a web application they own or are authorized to assess. Do not perform exploitation, brute force, intrusive scanning, or bypass attempts.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Web Security Assessment

## Purpose

Produce a bounded, non-invasive review of web security configuration based on supplied or explicitly authorized evidence.

## When to Use

Activate this skill when the user asks for work matching this scope: Assess supplied web response headers, cookie attributes, TLS/certificate details, and configuration evidence for defensive security improvements. Use when the user requests a review of a web application they own or are authorized to assess. Do not perform exploitation, brute force, intrusive scanning, or bypass attempts.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Authorized domain or supplied response/configuration evidence; application context; expected browser clients; scope and any rate or access constraints.

## Workflow

1. **Confirm authorization and scope.** Use only the domain and paths the user is authorized to assess. If authorization or scope is uncertain, analyze supplied headers and configuration files only.
2. **Collect passive evidence.** Prefer user-provided HTTP response headers, cookie metadata, TLS certificate summaries, reverse-proxy settings, and framework configuration.
3. **Review transport controls.** Check whether HTTPS is used, certificate validity information is available, and HTTP-to-HTTPS behavior is documented. Do not attempt downgrade or interception tests.
4. **Review response headers.** Evaluate relevant headers such as Content-Security-Policy, Strict-Transport-Security, X-Content-Type-Options, Referrer-Policy, and framing protections in context.
5. **Review cookies.** Check Secure, HttpOnly, SameSite, Path, Domain, and lifetime attributes using metadata only; do not reproduce session values.
6. **Evaluate context.** Account for application architecture and legitimate exceptions. Avoid treating every absent header as a confirmed vulnerability.
7. **Write remediation.** Recommend targeted configuration changes and safe validation steps. Explain potential compatibility impacts, especially for CSP and HSTS.
8. **Report evidence.** Separate observed configuration from unverified assumptions and note any headers or endpoints not examined.

## Decision Rules

- Use read-only, non-invasive evidence collection.
- Do not enumerate hidden paths, test credentials, exploit vulnerabilities, or stress the target.
- A missing header is a configuration observation; impact depends on application context.
- Do not claim a site is secure from a header-only review.

## Safety and Boundaries

Only assess systems the user owns or has explicit permission to review. No exploitation, brute force, evasion, intrusive scanning, or denial-of-service testing. Mask cookies and identifiers.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Include scope, evidence source and timestamp if supplied, observations by control, risk and confidence, recommended configuration direction, validation plan, and limitations.

## Examples

### Example request

> “Review these response headers and cookie attributes from my test application. Give a prioritized hardening report without sending additional requests.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

A passive configuration review cannot establish application security or replace a full authorized assessment. TLS and browser behavior can vary by client and deployment.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
