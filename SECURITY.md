# Security Policy

## Scope

`natural-zh` 只包含 Markdown 文本规则、客户端静态配置文件以及零外部依赖的本地校验脚本（`scripts/validate.py`），不发起网络请求，不收集或持久化用户数据，也不要求任何 API Key。

安全相关问题主要包括：

- 规则文本中存在可能诱发提示词注入（Prompt Injection）或让 Agent 越权执行命令、修改受保护文件的漏洞；
- 本地校验脚本或 GitHub Actions 工作流中的安全缺陷；
- 分发清单（如 `.claude-plugin/` 或 `agents/openai.yaml`）中异常的外部引用或权限声明。

## Reporting a Vulnerability

如发现安全隐患，请**不要**直接在公开 Issue 中披露可利用细节，请通过以下方式私下反馈：

- 在 GitHub 仓库的 **Security → Advisories** 提交私密报告（如果仓库已开启 Private Vulnerability Reporting）；
- 或发送邮件至维护者邮箱（见仓库提交记录中的维护者联系信息），标题注明 `[Security] natural-zh`。

我们会在收到报告后尽快核实、给出修复计划，并在发布补丁后公开致谢（如报告者同意）。
