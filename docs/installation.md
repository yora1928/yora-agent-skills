# Installation and use

Agent Skills are directories, not packages that must be installed with `pip`. The Python requirements in this repository are only for maintaining and validating the repository.

## Generic installation

1. Choose an individual skill directory from `skills/`.
2. Read its `SKILL.md` and any linked references.
3. Copy the skill directory, preserving its name and internal structure, to the skills directory recognized by your agent product.
4. Refresh or restart the agent if needed.
5. Give the agent a task that matches the description in the frontmatter.

For example, to use `codebase-explorer`, copy the `codebase-explorer/` directory itself. Do not rename `SKILL.md` or flatten the supporting files.

## Product-specific paths

Agent products may use different discovery directories, import flows, or additional configuration. Check the current official documentation for your selected product. Do not assume that the repository's category folders can be copied unchanged into every product's discovery directory; in some cases, copy the individual skill folders into the expected location.

## Repository development setup

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## Validate and regenerate

```bash
python scripts/validate_skills.py --strict
python -m pytest
python scripts/generate_catalog.py
```
