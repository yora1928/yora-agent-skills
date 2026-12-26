---
name: technical-refactoring
description: >-
  Plan and perform behavior-preserving code restructuring to improve clarity, modularity, or maintainability. Use when the user requests refactoring or a design cleanup. Do not use to introduce new product behavior or perform broad rewrites without an agreed scope.
license: MIT
metadata:
  author: yora1928
  version: "0.1.0"
---

# Technical Refactoring

## Purpose

Reduce structural complexity while preserving externally observable behavior and making the change easy to review and verify.

## When to Use

Activate this skill when the user asks for work matching this scope: Plan and perform behavior-preserving code restructuring to improve clarity, modularity, or maintainability. Use when the user requests refactoring or a design cleanup. Do not use to introduce new product behavior or perform broad rewrites without an agreed scope.

## Do Not Use When

- The requested task falls outside the scope stated in the description.
- Required authorization, source material, or context is missing and cannot be safely assumed.
- The user is asking for a different type of work better handled by a more specific skill.

## Inputs to Confirm

Target files or module; desired maintainability outcome; existing tests; compatibility constraints; approval to edit files.

## Workflow

1. **Set boundaries.** Identify the code to refactor, desired outcome, non-goals, public interfaces, and compatibility constraints.
2. **Establish baseline.** Read callers and tests. Run relevant tests or record that no baseline could be executed.
3. **Identify refactoring seam.** Select one small transformation such as extracting a function, clarifying a boundary, or removing duplicated logic.
4. **Plan behavior preservation.** List the behavior and edge cases that must remain unchanged. Add characterization tests if the contract is unclear and authorized.
5. **Apply one change at a time.** Keep edits small and avoid mixing formatting, dependency upgrades, and feature work.
6. **Verify.** Run focused tests, static checks, and a diff review. Compare public signatures and serialized outputs when relevant.
7. **Report trade-offs.** Explain improvements, compatibility implications, and any deferred cleanup.

## Decision Rules

- Prefer incremental changes over wholesale rewrites.
- Do not change public behavior under the label of refactoring.
- Do not add dependencies without explaining the need.
- If tests are absent, disclose the increased verification risk.

## Safety and Boundaries

Do not modify files unless authorized. Preserve user changes and avoid overwriting unrelated work. Ask before changing public APIs, migrations, or persisted data formats.

Before any action that changes files, configuration, services, infrastructure, or external state, explain the proposed change and obtain explicit user approval. If the environment does not provide a required tool or permission, stop and state the limitation.

## Output Format

Provide scope, baseline, proposed transformation, files changed, behavior-preservation checks, verification results, and trade-offs.

## Examples

### Example request

> “Refactor this 300-line module into smaller components without changing its public API or output format.”

### Expected behavior

Follow the workflow, cite the evidence available in the working context, distinguish verified results from assumptions, and disclose any step that could not be completed.

## Limitations

Behavior preservation is difficult to prove without adequate tests and representative runtime data.

This skill provides instructions to an AI agent. Actual behavior depends on the host agent, available tools, permissions, and the quality of supplied evidence.
