"""Unit tests for scripts/validate.py."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate  # noqa: E402


class ValidatePackageTests(unittest.TestCase):
    def test_current_repository_passes_validation(self) -> None:
        errors, summary = validate.validate_skill_package(ROOT)
        self.assertEqual(errors, [])
        self.assertGreaterEqual(summary["eval_cases"], 10)
        self.assertEqual(summary["references"], 4)

    def test_parse_frontmatter_reads_nested_metadata(self) -> None:
        sample = "---\nname: natural-zh\nlicense: MIT\nmetadata:\n  version: \"1.2.3\"\n---\n# Title\n"
        fm, body = validate.parse_frontmatter(sample)
        self.assertEqual(fm["name"], "natural-zh")
        self.assertEqual(fm["license"], "MIT")
        self.assertEqual(fm["metadata"], {"version": "1.2.3"})
        self.assertEqual(body, "# Title\n")

    def test_version_mismatch_is_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(
                ROOT,
                copy_root,
                ignore=shutil.ignore_patterns(".git", "__pycache__"),
            )
            plugin_path = copy_root / ".claude-plugin" / "plugin.json"
            plugin_path.write_text(
                plugin_path.read_text(encoding="utf-8").replace(
                    '"version":', '"version": "9.9.9", "_old":'
                ),
                encoding="utf-8",
            )
            errors, _ = validate.validate_skill_package(copy_root)
            self.assertTrue(any("Version mismatch" in err for err in errors), errors)

    def test_orphan_reference_file_is_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(
                ROOT,
                copy_root,
                ignore=shutil.ignore_patterns(".git", "__pycache__"),
            )
            (copy_root / "references" / "unused.md").write_text("# Unused\n", encoding="utf-8")
            errors, _ = validate.validate_skill_package(copy_root)
            self.assertTrue(any("Unreferenced files" in err for err in errors), errors)


class MarkdownProtectionTests(unittest.TestCase):
    BEFORE = """---
title: Sync CLI
---

## 快速开始

在当今时代，本工具致力于赋能无缝同步。运行 `sync-cli --watch ./notes`，详见 [配置文档](./config.md)。

| 参数 | 默认值 |
| --- | --- |
| interval | 30 |

```bash
sync-cli --watch ./notes --interval 30
```
"""

    def test_prose_only_edit_passes(self) -> None:
        after = self.BEFORE.replace(
            "在当今时代，本工具致力于赋能无缝同步。",
            "本工具用于自动同步本地目录。",
        )
        result = validate.compare_markdown_texts(self.BEFORE, after)
        self.assertTrue(result["passed"])

    def test_modified_heading_or_inline_code_fails(self) -> None:
        after = self.BEFORE.replace("## 快速开始", "## 使用方式").replace(
            "`sync-cli --watch ./notes`", "`sync-cli --all ./notes`"
        )
        result = validate.compare_markdown_texts(self.BEFORE, after)
        self.assertFalse(result["passed"])
        self.assertFalse(result["preserved"]["headings"])
        self.assertFalse(result["preserved"]["inline_code"])
        self.assertTrue(result["preserved"]["fenced_code"])
        self.assertTrue(result["preserved"]["link_targets"])


if __name__ == "__main__":
    unittest.main()
