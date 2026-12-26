from pathlib import Path
import validate_skills as vs

VALID = """---
name: {name}
description: A useful test skill. Use when verifying validator behavior.
---
# Test skill

## Purpose
A focused test fixture.

## Workflow
1. Inspect the input and record evidence.

## Safety and Boundaries
Read-only tests.

## Limitations
Only a test fixture.
"""


def make_skill(root: Path, category: str, directory: str, content: str | None = None) -> Path:
    folder = root / "skills" / category / directory
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(content if content is not None else VALID.format(name=directory), encoding="utf-8")
    return folder


def test_valid_skill_passes(tmp_path: Path):
    make_skill(tmp_path, "category", "valid-skill")
    result = vs.validate_repo(tmp_path)
    assert result.skill_count == 1
    assert not result.errors


def test_missing_skills_directory_is_error(tmp_path: Path):
    result = vs.validate_repo(tmp_path)
    assert any("skills/" in item.text for item in result.errors)


def test_empty_skills_tree_warns(tmp_path: Path):
    (tmp_path / "skills").mkdir()
    result = vs.validate_repo(tmp_path)
    assert result.skill_count == 0
    assert not result.errors
    assert result.warnings


def test_missing_frontmatter_fails(tmp_path: Path):
    make_skill(tmp_path, "cat", "no-frontmatter", "# No metadata\n")
    assert vs.validate_repo(tmp_path).errors


def test_unclosed_frontmatter_fails(tmp_path: Path):
    make_skill(tmp_path, "cat", "unclosed", "---\nname: unclosed\ndescription: hello\n")
    assert any("not closed" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_invalid_yaml_fails(tmp_path: Path):
    make_skill(tmp_path, "cat", "bad-yaml", "---\nname: [broken\ndescription: x\n---\n")
    assert any("Invalid YAML" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_missing_name_fails(tmp_path: Path):
    make_skill(tmp_path, "cat", "missing-name", "---\ndescription: Some description\n---\n")
    assert any("name" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_missing_description_fails(tmp_path: Path):
    make_skill(tmp_path, "cat", "missing-description", "---\nname: missing-description\n---\n")
    assert any("description" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_bad_name_format_fails(tmp_path: Path):
    make_skill(tmp_path, "cat", "Bad_Name", "---\nname: Bad_Name\ndescription: Description with enough length. Use when testing.\n---\n")
    assert any("kebab-case" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_directory_name_must_match(tmp_path: Path):
    make_skill(tmp_path, "cat", "folder-name", "---\nname: other-name\ndescription: Description with enough length. Use when testing.\n---\n")
    assert any("does not match" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_name_length_limit(tmp_path: Path):
    name = "a" * 65
    make_skill(tmp_path, "cat", name, f"---\nname: {name}\ndescription: Description with enough length. Use when testing.\n---\n")
    assert any("exceeds 64" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_description_length_limit(tmp_path: Path):
    name = "long-description"
    desc = "x" * 1025
    make_skill(tmp_path, "cat", name, f"---\nname: {name}\ndescription: {desc}\n---\n")
    assert any("description' exceeds" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_duplicate_names_fail(tmp_path: Path):
    make_skill(tmp_path, "cat-a", "same-name")
    make_skill(tmp_path, "cat-b", "same-name")
    assert any("Duplicate skill name" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_metadata_requires_string_map(tmp_path: Path):
    content = "---\nname: bad-meta\ndescription: Description with enough length. Use when testing.\nmetadata:\n  author: 42\n---\n"
    make_skill(tmp_path, "cat", "bad-meta", content)
    assert any("metadata" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_compatibility_length_limit(tmp_path: Path):
    name = "compat-too-long"
    content = f"---\nname: {name}\ndescription: Description with enough length. Use when testing.\ncompatibility: {'x' * 501}\n---\n"
    make_skill(tmp_path, "cat", name, content)
    assert any("compatibility' exceeds" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_broken_reference_fails(tmp_path: Path):
    content = VALID.format(name="broken-ref") + "\nRead [notes](references/missing.md).\n"
    make_skill(tmp_path, "cat", "broken-ref", content)
    assert any("Broken resource reference" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_existing_reference_passes(tmp_path: Path):
    folder = make_skill(tmp_path, "cat", "good-ref", VALID.format(name="good-ref") + "\nRead [notes](references/notes.md).\n")
    (folder / "references").mkdir()
    (folder / "references" / "notes.md").write_text("Reference", encoding="utf-8")
    assert not vs.validate_repo(tmp_path).errors


def test_reference_path_traversal_fails(tmp_path: Path):
    content = VALID.format(name="path-escape") + "\nRead [outside](references/../../../../secret.txt).\n"
    make_skill(tmp_path, "cat", "path-escape", content)
    assert any("escapes skill directory" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_personal_path_warns(tmp_path: Path):
    content = VALID.format(name="personal-path") + "\nExample: /Users/someone/private/project\n"
    make_skill(tmp_path, "cat", "personal-path", content)
    assert any("personal absolute path" in m.text.lower() for m in vs.validate_repo(tmp_path).warnings)


def test_category_skill_layout_is_required(tmp_path: Path):
    folder = tmp_path / "skills" / "flat-skill"
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(VALID.format(name="flat-skill"), encoding="utf-8")
    assert any("category>/<skill-name>" in m.text for m in vs.validate_repo(tmp_path).errors)


def test_description_trigger_warning(tmp_path: Path):
    content = "---\nname: no-trigger\ndescription: A sufficiently long description without a routing phrase.\n---\n"
    make_skill(tmp_path, "cat", "no-trigger", content)
    assert any("when the skill should be used" in m.text for m in vs.validate_repo(tmp_path).warnings)


def test_strict_mode_returns_two_for_warnings(tmp_path: Path):
    content = "---\nname: warning-only\ndescription: A sufficiently long description without routing words.\n---\n"
    make_skill(tmp_path, "cat", "warning-only", content)
    assert vs.main(["--root", str(tmp_path), "--strict"]) == 2


def test_non_strict_mode_allows_warnings(tmp_path: Path):
    content = "---\nname: warning-only\ndescription: A sufficiently long description without routing words.\n---\n"
    make_skill(tmp_path, "cat", "warning-only", content)
    assert vs.main(["--root", str(tmp_path)]) == 0
