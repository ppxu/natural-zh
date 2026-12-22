#!/usr/bin/env python3
"""Validate natural-zh skill files and optional Markdown protected structure.

Zero external dependencies (Python 3.9+ stdlib only).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise SystemExit(f"Cannot read {path}: {exc}") from exc


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.DOTALL)
    if not match:
        raise SystemExit("SKILL.md must begin with YAML frontmatter delimited by ---")
    raw_yaml, body = match.group(1), match.group(2)

    data: dict[str, object] = {}
    current_map_key: str | None = None
    for raw_line in raw_yaml.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if raw_line.startswith("  "):
            if current_map_key is None:
                raise SystemExit(f"Unexpected indented YAML line: {raw_line}")
            key, sep, val = raw_line.strip().partition(":")
            if not sep:
                raise SystemExit(f"Invalid nested YAML line: {raw_line}")
            nested = data[current_map_key]
            assert isinstance(nested, dict)
            nested[key.strip()] = val.strip().strip('"').strip("'")
            continue
        key, sep, val = raw_line.partition(":")
        if not sep:
            raise SystemExit(f"Invalid YAML line in frontmatter: {raw_line}")
        key = key.strip()
        val = val.strip()
        if val == "":
            data[key] = {}
            current_map_key = key
        else:
            data[key] = val.strip('"').strip("'")
            current_map_key = None
    return data, body


def validate_skill_package() -> None:
    errors: list[str] = []

    skill_path = ROOT / "SKILL.md"
    skill_text = read_text(skill_path)
    frontmatter, body = parse_frontmatter(skill_text)

    unknown_keys = set(frontmatter) - ALLOWED_FRONTMATTER_KEYS
    if unknown_keys:
        errors.append(f"Unsupported SKILL.md frontmatter keys: {sorted(unknown_keys)}")

    name = str(frontmatter.get("name", ""))
    if not SKILL_NAME_RE.match(name) or len(name) > 64:
        errors.append(f"Invalid skill name: {name!r}")
    if name != "natural-zh":
        errors.append(f"Expected skill name 'natural-zh', got {name!r}")

    description = str(frontmatter.get("description", ""))
    if not description:
        errors.append("SKILL.md description is required")
    elif len(description) > 1024:
        errors.append(f"SKILL.md description too long: {len(description)} > 1024")

    if frontmatter.get("license") != "MIT":
        errors.append("SKILL.md should declare license: MIT")

    metadata = frontmatter.get("metadata")
    version = metadata.get("version", "") if isinstance(metadata, dict) else ""
    if not isinstance(version, str) or not SEMVER_RE.match(version):
        errors.append(f"SKILL.md metadata.version must be semver, got {version!r}")

    skill_lines = len(skill_text.splitlines())
    if skill_lines > 80:
        errors.append(f"Keep SKILL.md lean (<= 80 lines); currently {skill_lines} lines")

    # Check references linked from SKILL.md and verify no orphaned or missing files.
    refs_dir = ROOT / "references"
    if not refs_dir.is_dir():
        errors.append("Missing references/ directory")
        actual_refs: set[str] = set()
    else:
        actual_refs = {f"references/{p.name}" for p in refs_dir.glob("*.md")}

    linked_refs = set(re.findall(r"references/[a-zA-Z0-9._-]+\.md", body))
    missing_refs = sorted(linked_refs - actual_refs)
    orphan_refs = sorted(actual_refs - linked_refs)
    if missing_refs:
        errors.append(f"SKILL.md references missing files: {missing_refs}")
    if orphan_refs:
        errors.append(f"Unreferenced files in references/: {orphan_refs}")

    for rel in sorted(actual_refs):
        ref_lines = len(read_text(ROOT / rel).splitlines())
        if ref_lines > 90:
            errors.append(f"Keep {rel} focused (<= 90 lines); currently {ref_lines} lines")

    # Check agents/openai.yaml
    openai_yaml_path = ROOT / "agents" / "openai.yaml"
    if not openai_yaml_path.is_file():
        errors.append("Missing agents/openai.yaml")
    else:
        openai_yaml = read_text(openai_yaml_path)
        for required_key in (
            "interface:",
            "display_name:",
            "short_description:",
            "default_prompt:",
            "policy:",
            "allow_implicit_invocation:",
        ):
            if required_key not in openai_yaml:
                errors.append(f"agents/openai.yaml missing {required_key}")

    # Check dist/natural-zh-lite.md
    lite_path = ROOT / "dist" / "natural-zh-lite.md"
    if not lite_path.is_file():
        errors.append("Missing dist/natural-zh-lite.md")
    else:
        lite_lines = len(read_text(lite_path).splitlines())
        if lite_lines > 40:
            errors.append(
                f"Keep dist/natural-zh-lite.md concise (<= 40 lines); currently {lite_lines}"
            )

    # Check LICENSE, README.md, CHANGELOG.md
    if not (ROOT / "LICENSE").is_file():
        errors.append("Missing LICENSE file")

    readme_path = ROOT / "README.md"
    if not readme_path.is_file():
        errors.append("Missing README.md")
    else:
        readme_text = read_text(readme_path)
        for target in re.findall(r"\]\(((?!https?://|#|mailto:)[^)]+)\)", readme_text):
            clean_target = target.split("#", 1)[0]
            if clean_target and not (ROOT / clean_target).exists():
                errors.append(f"Broken relative link in README.md: {target}")

    changelog_path = ROOT / "CHANGELOG.md"
    if not changelog_path.is_file():
        errors.append("Missing CHANGELOG.md")
    else:
        changelog_text = read_text(changelog_path)
        heading = re.search(r"(?m)^## \[?([0-9]+\.[0-9]+\.[0-9]+)\]?", changelog_text)
        if not heading:
            errors.append("CHANGELOG.md missing semver heading")
        elif version and heading.group(1) != version:
            errors.append(
                f"Version mismatch: SKILL.md has {version}, CHANGELOG.md top entry has {heading.group(1)}"
            )

    # Check evals/cases.json
    evals_path = ROOT / "evals" / "cases.json"
    if not evals_path.is_file():
        errors.append("Missing evals/cases.json")
    else:
        try:
            payload = json.loads(read_text(evals_path))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in evals/cases.json: {exc}")
        else:
            if payload.get("skill") != "natural-zh":
                errors.append("evals/cases.json skill field must be 'natural-zh'")
            if version and payload.get("version") != version:
                errors.append(
                    f"Version mismatch: evals/cases.json has {payload.get('version')}, expected {version}"
                )
            cases = payload.get("cases")
            if not isinstance(cases, list) or len(cases) < 5:
                errors.append("evals/cases.json must contain at least 5 test cases")
            else:
                seen_ids: set[str] = set()
                for item in cases:
                    cid = item.get("id")
                    if not cid or cid in seen_ids:
                        errors.append(f"Missing or duplicate eval case id: {cid!r}")
                    seen_ids.add(str(cid))
                    if not item.get("prompt") or not item.get("checks"):
                        errors.append(f"Eval case {cid!r} must have prompt and checks")
                    ref = item.get("reference")
                    if ref is not None and ref not in actual_refs:
                        errors.append(f"Eval case {cid!r} points to missing reference: {ref}")

    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        raise SystemExit(1)

    print(
        f"natural-zh v{version} valid "
        f"(SKILL.md: {skill_lines} lines, {len(actual_refs)} references, "
        f"{len(payload['cases'])} eval cases)"
    )


def protected_markdown_parts(text: str) -> dict[str, object]:
    frontmatter = re.match(r"\A---\n.*?\n---\n", text, re.S)
    return {
        "frontmatter": frontmatter.group(0) if frontmatter else None,
        "fenced_code": re.findall(r"^```[^\n]*\n.*?^```[ \t]*$", text, re.M | re.S),
        "inline_code": re.findall(r"(?<!`)`([^`\n]+)`(?!`)", text),
        "headings": re.findall(r"^#{1,6} .+$", text, re.M),
        "link_targets": re.findall(r"\]\(([^\n)]+)\)", text),
        "table_rows": re.findall(r"^\|.*\|$", text, re.M),
    }


def check_markdown_files(before_path: Path, after_path: Path) -> None:
    before = protected_markdown_parts(read_text(before_path))
    after = protected_markdown_parts(read_text(after_path))
    preserved = {key: before[key] == after[key] for key in before}
    result = {"preserved": preserved, "passed": all(preserved.values())}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["passed"]:
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-markdown",
        nargs=2,
        metavar=("BEFORE", "AFTER"),
        help="Verify protected Markdown parts remain intact after editing.",
    )
    args = parser.parse_args()
    if args.check_markdown:
        check_markdown_files(Path(args.check_markdown[0]), Path(args.check_markdown[1]))
    else:
        validate_skill_package()


if __name__ == "__main__":
    main()
