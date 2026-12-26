# Architecture

## Purpose

YORA Agent Skills is a collection of focused, reusable agent instructions. It does not provide an agent runtime, model, or guarantee of tool availability.

## Design

```mermaid
flowchart TD
    A[User request] --> B[Agent skill discovery]
    B --> C[Skill name and description]
    C --> D[Load selected SKILL.md]
    D --> E{Need supporting material?}
    E -- Yes --> F[Read references or run an optional helper]
    E -- No --> G[Follow workflow]
    F --> G
    G --> H[Evidence-based result and limitations]
```

## Repository organization

Skills are grouped under `skills/<category>/<skill-name>/`. Every skill directory contains a `SKILL.md`. Optional supporting files live inside that skill directory, usually under `references/`, `scripts/`, or `assets/`.

The nested categories are a repository cataloging choice. Some agent products may require skills to be copied or installed into a specific directory structure; consult the product's current documentation before installation.

## Skill design rules

1. Keep one clear job per skill.
2. Use metadata for routing and the body for procedures.
3. Make workflows observable and verifiable.
4. Separate facts, assumptions, and recommendations.
5. Keep state-changing actions behind explicit user approval.
6. Keep cybersecurity workflows authorized and defensive.

## Maintenance tooling

- `scripts/validate_skills.py` checks metadata and repository-specific structure.
- `scripts/generate_catalog.py` creates the human-readable skill catalog.
- `tests/` checks validator behavior.
- `.github/workflows/validate.yml` runs validation and tests on pushes and pull requests.
