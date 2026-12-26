# Contributing

Thank you for considering a contribution to YORA Agent Skills.

## Before opening a pull request

1. Choose one specific user problem and check [`docs/skill-catalog.md`](docs/skill-catalog.md) for overlap.
2. Create a skill from [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md).
3. Put it under `skills/<category>/<skill-name>/SKILL.md`.
4. Keep the `name` identical to the skill directory name.
5. Write a precise description that states what the skill does and when to use it.
6. Include concrete, verifiable workflow steps and explicit limitations.
7. Add references only when they provide detail that does not belong in the main instructions.
8. Run validation and tests, then regenerate the catalog.

## Local checks

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py --strict
python scripts/generate_catalog.py
python -m pytest
```

## Skill quality expectations

- One skill should solve one coherent task.
- Do not duplicate another skill's workflow.
- Distinguish observed facts, assumptions, and recommendations.
- Never fabricate tool access, test results, citations, or platform support.
- For operations that can change state, require explicit user approval before execution.
- Cybersecurity content must remain authorized and defensive.
- Do not include credentials, personal data, or private infrastructure details in examples.

## Pull request content

Explain the problem, intended activation conditions, what changed, how it was validated, and any known limitations. Include sample inputs and expected output behavior where useful.
