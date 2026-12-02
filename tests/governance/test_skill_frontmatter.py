from __future__ import annotations

from pathlib import Path

import yaml

from xninetzy.skills.registry import (
    FRONTMATTER_PATTERN,
    SkillValidationError,
    builtin_skill_dir,
    parse_skill_markdown,
)

ROOT = builtin_skill_dir()


def _iter_skill_files() -> list[Path]:
    return sorted(ROOT.glob("*/SKILL.md"))


def test_skill_catalog_yaml_parses() -> None:
    for sm in _iter_skill_files():
        match = FRONTMATTER_PATTERN.match(sm.read_text(encoding="utf-8"))
        assert match is not None, f"Missing frontmatter: {sm}"
        frontmatter = yaml.safe_load(match.group(1))
        assert isinstance(frontmatter, dict), f"Frontmatter must be a mapping: {sm}"
        assert frontmatter.get("name"), f"Missing name: {sm}"
        assert frontmatter.get("description"), f"Missing description: {sm}"


def test_canonical_skill_catalog_validates() -> None:
    broken: dict[str, str] = {}
    for sm in _iter_skill_files():
        try:
            parse_skill_markdown(sm.read_text(encoding="utf-8"), path=sm, source="builtin")
        except (OSError, UnicodeError, SkillValidationError) as exc:
            broken[sm.parent.name] = str(exc)
    assert not broken, f"Invalid canonical skill definitions: {broken}"


def test_legacy_underscore_mirrors_are_removed() -> None:
    for name in ("exam_qa", "process_engineering"):
        assert not (ROOT / name).exists(), f"legacy mirror reintroduced: {name}"


def test_frontmatter_pattern_requires_trailing_newline() -> None:
    good = "---\nname: a\n---\nbody\n"
    assert FRONTMATTER_PATTERN.match(good) is not None
    bad_no_close = "---\nname: a\nbody\n"
    assert FRONTMATTER_PATTERN.match(bad_no_close) is None


def test_builtin_skill_dir_points_into_repo() -> None:
    assert ROOT.exists(), f"builtin skill dir does not exist: {ROOT}"
    assert ROOT.name == "skills"
    assert ROOT.parent.name == ".agents"
