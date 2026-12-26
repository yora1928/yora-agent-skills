---
name: test-engineering
description: >-
  Design, review, and implement focused tests for software behavior, edge cases, and regressions. Use when the user asks for unit, integration, or regression test planning or implementation. Do not claim coverage quality from test count alone or execute tests that affect production data.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Test Engineering

## Purpose

Create a test strategy that verifies observable contracts and catches likely regressions with maintainable, deterministic tests.

## When to Use

Activate this skill when the user asks for work matching this scope: Design, review, and implement focused tests for software behavior, edge cases, and regressions. Use when the user asks for unit, integration, or regression test planning or implementation. Do not claim coverage quality from test count alone or execute tests that affect production data.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Feature or code under test; expected behavior; existing test framework; test data constraints; permission to add or run tests.

## Workflow

1. **Extract the contract.** Translate requirements into observable inputs, outputs, state changes, errors, and invariants.
2. **Inspect current tests.** Identify framework, fixtures, naming conventions, setup/teardown, mocks, and existing coverage of the target behavior.
3. **Design cases.** Cover normal behavior, boundaries, invalid input, error paths, state transitions, and regression scenarios proportional to risk.
4. **Choose test level.** Use unit tests for isolated logic, integration tests for component boundaries, and end-to-end tests only for critical user workflows.
5. **Implement tests.** Use deterministic fixtures and explicit assertions. Avoid shared mutable state, arbitrary sleeps, and mocks that merely repeat implementation details.
6. **Run and diagnose.** Run focused tests first. Capture exact command and output. If a test fails, distinguish product defect from test setup or environment issue.
7. **Review maintainability.** Check test names, failure messages, isolation, runtime, cleanup, and whether each test protects a meaningful contract.

## Decision Rules

- Do not equate line coverage with correctness.
- Do not weaken assertions just to get a green suite.
- Do not use live customer or personal data in fixtures.
- Mark flaky or environment-dependent tests explicitly.

## Safety and Boundaries

Do not point test suites at production services or databases unless the user explicitly authorizes a safe test environment. Do not delete or reset data without approval.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Provide test objective, case matrix, files changed, test commands actually run, results, skipped cases, and remaining coverage risks.

## Examples

### Example request

> “Add tests for this parser covering valid input, empty input, malformed delimiters, Unicode, and a regression for the reported bug.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Tests only cover scenarios encoded in them. No finite test suite proves the absence of defects.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
