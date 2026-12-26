#!/usr/bin/env python3
"""Validate YORA Agent Skills metadata and repository conventions."""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required. Install with: python -m pip install -r requirements-dev.txt", file=sys.stderr)
    raise SystemExit(3)

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_COMPATIBILITY = 500
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
DANGEROUS_PATTERNS = (
    (re.compile(r"\bcurl\b[^\n|]*\|\s*(?:ba)?sh\b", re.I), "piped remote script into a shell"),
    (re.compile(r"\bwget\b[^\n|]*\|\s*(?:ba)?sh\b", re.I), "piped remote script into a shell"),
    (re.compile(r"\brm\s+-rf\s+/(?:\s|$)", re.I), "recursive deletion rooted at filesystem root"),
)
PERSONAL_PATH_PATTERNS = (
    re.compile(r"/Users/[^/\s]+/"),
    re.compile(r"/home/[^/\s]+/"),
    re.compile(r"[A-Za-z]:[\\/]Users[\\/][^\\/\s]+", re.I),
)
LINK_RE = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
EXPLICIT_RESOURCE_RE = re.compile(r"(?<![\w./-])((?:references|scripts|assets)/[A-Za-z0-9._/-]+)")


@dataclass
class Message:
    level: str
    path: str
    text: str


@dataclass
class Report:
    messages: list[Message] = field(default_factory=list)
    skill_count: int = 0

    @property
    def errors(self) -> list[Message]:
        return [m for m in self.messages if m.level == "error"]

    @property
    def warnings(self) -> list[Message]:
        return [m for m in self.messages if m.level == "warning"]

    def add(self, level: str, path: Path, text: str) -> None:
        self.messages.append(Message(level, path.as_posix(), text))


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str, str | None]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, "SKILL.md must begin with YAML frontmatter ('---')"
    closing = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if closing is None:
        return None, "", "YAML frontmatter is not closed"
    try:
        data = yaml.safe_load("\n".join(lines[1:closing]))
    except yaml.YAMLError as exc:
        return None, "\n".join(lines[closing + 1:]), f"Invalid YAML frontmatter: {exc}"
    if not isinstance(data, dict):
        return None, "\n".join(lines[closing + 1:]), "YAML frontmatter must be a mapping"
    return data, "\n".join(lines[closing + 1:]), None


def discover_skills(root: Path) -> list[Path]:
    skill_root = root / "skills"
    if not skill_root.is_dir():
        return []
    return sorted(p for p in skill_root.rglob("SKILL.md") if p.is_file())


def check_resource_reference(raw: str, skill_dir: Path) -> str | None:
    # Ignore external URLs, anchors, mailto, and template expressions.
    target = raw.strip().split()[0].strip("<>")
    if not target or target.startswith(("http://", "https://", "mailto:", "#", "data:")):
        return None
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return None
    if target.startswith(("references/", "scripts/", "assets/")):
        resolved = (skill_dir / target).resolve()
        try:
            resolved.relative_to(skill_dir.resolve())
        except ValueError:
            return f"Resource reference escapes skill directory: {raw}"
        if not resolved.exists():
            return f"Broken resource reference: {raw}"
    return None


def validate_skill(skill_md: Path, root: Path, report: Report, seen: dict[str, Path]) -> None:
    rel = skill_md.relative_to(root)
    skill_dir = skill_md.parent
    try:
        text = skill_md.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        report.add("error", rel, f"Cannot read skill file: {exc}")
        return

    fm, body, error = parse_frontmatter(text)
    if error:
        report.add("error", rel, error)
        return
    assert fm is not None

    unknown = sorted(set(fm) - ALLOWED_FIELDS)
    if unknown:
        report.add("warning", rel, f"Unknown frontmatter field(s): {', '.join(unknown)}")

    name = fm.get("name")
    name_valid = isinstance(name, str) and bool(name.strip())
    if not name_valid:
        report.add("error", rel, "Missing or empty required 'name' field")
    else:
        if len(name) > MAX_NAME:
            report.add("error", rel, f"'name' exceeds {MAX_NAME} characters")
        if not NAME_RE.fullmatch(name):
            report.add("error", rel, "'name' must be lowercase kebab-case with letters, digits, and single hyphens")
        if name != skill_dir.name:
            report.add("error", rel, f"Directory '{skill_dir.name}' does not match frontmatter name '{name}'")
        if name in seen:
            report.add("error", rel, f"Duplicate skill name '{name}' also found at {seen[name].as_posix()}")
        else:
            seen[name] = rel

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        report.add("error", rel, "Missing or empty required 'description' field")
    else:
        if len(desc) > MAX_DESCRIPTION:
            report.add("error", rel, f"'description' exceeds {MAX_DESCRIPTION} characters")
        if len(desc.strip()) < 30:
            report.add("warning", rel, "Description is very short; add useful activation context")
        lower = desc.lower()
        if "when" not in lower and "use" not in lower:
            report.add("warning", rel, "Description should explain when the skill should be used")

    compatibility = fm.get("compatibility")
    if compatibility is not None:
        if not isinstance(compatibility, str) or not compatibility.strip():
            report.add("error", rel, "'compatibility' must be a non-empty string when present")
        elif len(compatibility) > MAX_COMPATIBILITY:
            report.add("error", rel, f"'compatibility' exceeds {MAX_COMPATIBILITY} characters")

    metadata = fm.get("metadata")
    if metadata is not None:
        if not isinstance(metadata, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in metadata.items()):
            report.add("error", rel, "'metadata' must be a mapping of string keys to string values")

    allowed_tools = fm.get("allowed-tools")
    if allowed_tools is not None and not isinstance(allowed_tools, str):
        report.add("error", rel, "'allowed-tools' must be a space-separated string when present")

    # Repository layout is intentionally category/skill-name/SKILL.md.
    relative_parts = skill_md.relative_to(root / "skills").parts
    if len(relative_parts) != 3:
        report.add("error", rel, "Skill must use skills/<category>/<skill-name>/SKILL.md layout")

    # Check explicit resource paths and Markdown links without following paths outside the skill.
    references = set(EXPLICIT_RESOURCE_RE.findall(body))
    references.update(match.group(1) for match in LINK_RE.finditer(body))
    for reference in sorted(references):
        problem = check_resource_reference(reference, skill_dir)
        if problem:
            report.add("error", rel, problem)

    for pattern in PERSONAL_PATH_PATTERNS:
        if pattern.search(text):
            report.add("warning", rel, "Possible personal absolute path found; verify it is not user-specific")
            break
    for pattern, label in DANGEROUS_PATTERNS:
        if pattern.search(body):
            report.add("warning", rel, f"Potentially risky shell pattern found ({label}); review context")

    for section in ("Purpose", "Workflow", "Safety", "Limitations"):
        if not re.search(rf"^##\s+.*{re.escape(section)}.*$", body, re.I | re.M):
            report.add("warning", rel, f"Recommended section related to '{section}' is missing")


def validate_repo(root: Path) -> Report:
    report = Report()
    skills = discover_skills(root)
    report.skill_count = len(skills)
    if not (root / "skills").is_dir():
        report.add("error", Path("skills"), "Repository does not contain a skills/ directory")
        return report
    if not skills:
        report.add("warning", Path("skills"), "No skills found under skills/<category>/<skill-name>/SKILL.md")
    seen: dict[str, Path] = {}
    for skill in skills:
        validate_skill(skill, root, report, seen)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate YORA Agent Skills.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root (default: current directory)")
    parser.add_argument("--strict", action="store_true", help="Return exit code 2 if warnings are present")
    parser.add_argument("--quiet", action="store_true", help="Print findings and final result only")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        print(f"ERROR: repository root does not exist: {root}", file=sys.stderr)
        return 3
    report = validate_repo(root)
    if not args.quiet:
        print(f"Validated {report.skill_count} skill(s) under {root / 'skills'}")
    for item in report.messages:
        label = "ERROR" if item.level == "error" else "WARN"
        print(f"[{label}] {item.path}: {item.text}")
    print(f"\nResult: {len(report.errors)} error(s), {len(report.warnings)} warning(s)")
    if report.errors:
        return 1
    if args.strict and report.warnings:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
