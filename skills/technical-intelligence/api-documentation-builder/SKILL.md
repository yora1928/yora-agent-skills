---
name: api-documentation-builder
description: >-
  Generate or review API documentation from supplied OpenAPI schemas, route definitions, types, and observed request/response examples. Use when the user asks to document API endpoints or contracts. Do not invent undocumented endpoints, authentication behavior, or response fields.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# API Documentation Builder

## Purpose

Create accurate API reference material that communicates endpoint contracts, authentication expectations, validation, errors, and examples.

## When to Use

Activate this skill when the user asks for work matching this scope: Generate or review API documentation from supplied OpenAPI schemas, route definitions, types, and observed request/response examples. Use when the user asks to document API endpoints or contracts. Do not invent undocumented endpoints, authentication behavior, or response fields.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

OpenAPI document or source routes; API version; authentication scheme; request/response schemas; known error behavior; audience.

## Workflow

1. **Identify contract source.** Prefer a maintained OpenAPI schema. If unavailable, inspect route definitions, request models, serializers, and tests.
2. **Inventory endpoints.** Record method, path, operation purpose, parameters, request body, response codes, and authentication requirements only where evidenced.
3. **Trace schemas.** Follow referenced models and reusable components. Identify required fields, types, constraints, nullability, and examples.
4. **Document error behavior.** Use declared or tested error responses. Do not invent status codes or error payloads based on convention.
5. **Create examples.** Use synthetic data and placeholder credentials. Make examples consistent with the declared schema and avoid real personal information.
6. **Check consistency.** Compare docs against route implementation and tests; flag discrepancies instead of silently choosing one source.
7. **Validate format.** If tooling is available, run an OpenAPI linter or parser. Report tool/version and result only if actually executed.
8. **Publish gaps.** List undocumented behavior, missing schemas, ambiguous authentication, and contract drift requiring owner confirmation.

## Decision Rules

- Do not infer that an endpoint exists from a client reference alone.
- Do not expose real tokens, customer data, or internal hostnames in examples.
- Distinguish schema-defined behavior from observed behavior.
- Use versioned examples when API versions differ.

## Safety and Boundaries

Use supplied or authorized API materials. Do not probe live endpoints or retrieve data unless explicitly authorized. Never include live credentials in examples.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Provide overview, authentication, endpoint table, per-endpoint request/response contract, error model, safe examples, version notes, validation status, and unresolved questions.

## Examples

### Example request

> “Generate API reference docs from this OpenAPI file and verify that examples respect the declared schemas.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

A schema may be stale or incomplete. Runtime behavior must be verified separately; generated documentation cannot resolve undocumented business rules.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
