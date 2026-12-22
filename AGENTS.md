# AGENTS.md

本文件面向在仓库中协助维护 `natural-zh` 的 AI Agent 与人类贡献者。

## 核心约束

1. **保持渐进披露与精炼篇幅**：
   - `SKILL.md` 控制在 80 行以内，每次调用只按最终用途读取 `references/` 下对应的一个文件（改稿/有样本时再加读 `references/edit.md`）。
   - 每个 `references/*.md` 控制在 90 行以内；`dist/natural-zh-lite.md` 控制在 40 行以内。
2. **不要写词语黑名单**：每条中文表达病灶都要明确“何时改 / 何时保留”，避免误伤专业术语与正常语感。
3. **版本同步**：升版时同步更新以下四处的 semver 版本号：
   - `SKILL.md` 的 `metadata.version`
   - `.claude-plugin/plugin.json` 的 `version`
   - `evals/cases.json` 的 `version`
   - `CHANGELOG.md` 顶部的版本标题
4. **文档同步**：修改核心规则后检查是否需要同步 `dist/natural-zh-lite.md` 与 `README.md`；保持说明文字本身没有 AI 套话。

## 校验与测试

提交前必须全部通过：

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```
