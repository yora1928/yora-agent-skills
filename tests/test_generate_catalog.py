from pathlib import Path
import generate_catalog as gc
from test_validate_skills import VALID, make_skill


def test_catalog_groups_and_links_skills(tmp_path: Path):
    make_skill(tmp_path, "software-engineering", "alpha-skill")
    make_skill(tmp_path, "cybersecurity", "beta-skill")
    rows = gc.load_skills(tmp_path)
    rendered = gc.render_catalog(rows)
    assert "## Cybersecurity" in rendered
    assert "## Software Engineering" in rendered
    assert "alpha-skill/SKILL.md" in rendered
    assert "Total skills: **2**" in rendered


def test_catalog_refuses_invalid_skill(tmp_path: Path):
    make_skill(tmp_path, "cat", "invalid", "---\nname: wrong\ndescription: Broken name. Use when testing.\n---\n")
    try:
        gc.load_skills(tmp_path)
    except ValueError as exc:
        assert "validation errors" in str(exc)
    else:
        raise AssertionError("Expected invalid repository to be rejected")
