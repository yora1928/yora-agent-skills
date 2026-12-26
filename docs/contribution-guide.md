# Contribution Guide

This is a short contributor workflow. See the root `CONTRIBUTING.md` for repository policy.

1. Select one problem and check the generated catalog for overlap.
2. Copy `templates/skill-template/SKILL.md` into a new directory under the correct category.
3. Replace every placeholder and make the metadata match the directory name.
4. Write specific activation conditions, inputs, workflow steps, verification, safety constraints, output format, and limitations.
5. Add only the reference files needed to support the workflow.
6. Run:

   ```bash
   python scripts/validate_skills.py --strict
   python -m pytest
   python scripts/generate_catalog.py
   ```

7. Submit a pull request that explains the intended user, tested behavior, and known limitations.
