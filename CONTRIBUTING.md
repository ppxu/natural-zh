# 贡献指南

感谢关注 `natural-zh`。本仓库主打“克制、高信噪比、按读者和用途分流”的中文表达规则，欢迎提交真实 Bad Case、规则微调建议、客户端兼容修复或测试样例。

## 贡献原则

修改或新增规则前，请先对照四条边界：

1. **宁缺毋滥，严控篇幅**：主文件 [SKILL.md](SKILL.md) 每次对话都会加载，保持在 80 行以内；每个 `references/*.md` 保持在 90 行以内。不要把特例堆成长清单。
2. **反黑名单一刀切**：不要新增“禁用某词/某标点”的绝对禁令。每一条新病灶都要同时交代**何时改**和**何时保留**。
3. **事实与边界优先**：任何规则都不能鼓励模型为了显得自然而编造数据、案例、亲历，或改写限定词、完成状态与归属关系。
4. **文档本身不带 AI 味**：README、规则说明和示例均应直接、平实，不堆空话。

## 常见贡献方式

### 1. 提交真实 Bad Case（最欢迎）

遇到以下情况，欢迎直接提 [Bad Case Issue](https://github.com/ppxu/natural-zh/issues/new?template=bad-case.yml)：

- AI 味没有去掉，或被改出了营销号味 / 刻意装熟腔；
- 改稿时改丢了数字、否定、条件、归因或时间状态；
- 误伤了正常表述、专业术语或本地 Markdown 的代码/链接/标题结构；
- 在某个客户端无法正常触发或读取 `references/`。

### 2. 提交 Pull Request

1. Fork 本仓库并从 `main` 切出开发分支。
2. 完成修改：
   - 修改核心规则或场景指南时，如有必要同步更新 [dist/natural-zh-lite.md](dist/natural-zh-lite.md)。
   - 新增或调整边界能力时，尽量在 [evals/cases.json](evals/cases.json) 补充对应的回归测试题。
   - 若升级版本号，保持 `SKILL.md`、`CHANGELOG.md`、`evals/cases.json` 和 `.claude-plugin/plugin.json` 版本一致。
3. 提交前在本地运行全部校验与单元测试：

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

4. 提交 PR 时按模板写清改动背景、修改范围以及本地验证结果。

## 提交信息约定

推荐使用简洁的 Conventional Commits 前缀：

- `feat:` 新增规则、场景能力、客户端支持或脚本功能
- `fix:` 修复误伤、漏判、链接错误或兼容问题
- `docs:` 仅文档、示例或社区说明调整
- `test:` 增补或调整评测用例与单元测试
- `chore:` CI、构建或维护性配置变更
