# Changelog

## 0.2.1

- **开源社区健康标准**：补齐 [CONTRIBUTING.md](CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)、[SECURITY.md](SECURITY.md)、[AGENTS.md](AGENTS.md)、PR 模板以及 Bad Case / Bug / 规则建议三套 GitHub Issue Form 模板。
- **跨端插件与工程配置**：新增 `.claude-plugin/plugin.json` 与 `.claude-plugin/marketplace.json` 支持 Claude Code 插件市场安装；补充 `.editorconfig` 与 `.gitattributes`。
- **测试与自动发布**：新增零依赖单元测试 [tests/test_validate.py](tests/test_validate.py)，扩展 [scripts/validate.py](scripts/validate.py) 检查插件清单与社区文件完整性，并增加打 tag 自动打包发布 GitHub Release 的工作流 `.github/workflows/release.yml`。

## 0.2.0

- **核心规则升级（[SKILL.md](SKILL.md)）**：明确“事实与边界保真 > 用户范围与体裁 > 读者与用途 > 表达自然度”四级优先级；补齐“只标问题不重写”审稿模式、本地文档结构保护，以及不做 AI 检测器背书的边界说明；补充 `license` 与 `metadata.version` 标准元数据。
- **场景指南深化（`references/*.md`）**：
  - `work.md`：新增周报汇报、PR/变更日志（禁止从 diff 脑补未证实效果）与本地文档原地修改保护。
  - `public.md`：增加“材料先于字数”反注水原则、中文语境优先与反营销号味边界，补齐 AI 腔 / 文章 / 口播三态对照。
  - `story.md`：补齐叙事高频陈词滥调治理，明确保留动作之外的必要心理描写，补充对白与动作改写对照。
  - `edit.md`：区分校对、润色、重写、只标问题、翻译润色五种编辑模式，新增 8 类中文高频 AI 味诊察表（逐条标明“何时改 / 何时保留”）。
- **多端可用与工程化**：新增网页端与规则文件直贴版 [dist/natural-zh-lite.md](dist/natural-zh-lite.md)、10 题场景评测集 [evals/cases.json](evals/cases.json)、零依赖校验脚本 [scripts/validate.py](scripts/validate.py)、GitHub Actions 自动校验与 MIT 协议。

## 0.1.0

- 初始发布：包含日常对话主规则 `SKILL.md`、四类按需加载的参考文件（`work.md`、`public.md`、`story.md`、`edit.md`）与 Codex 配置 `agents/openai.yaml`。
