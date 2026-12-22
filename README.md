# 好好说话 · natural-zh

[![Validate Skill](https://github.com/ppxu/natural-zh/actions/workflows/validate.yml/badge.svg)](https://github.com/ppxu/natural-zh/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/ppxu/natural-zh?style=flat-square)](https://github.com/ppxu/natural-zh/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-standard-555555?style=flat-square)](https://agentskills.io)

让 AI 按读者和用途调整中文表达。日常问答直接说清楚，写稿或改稿时按需读取对应指南，不把所有文字一律改成口语，也不拿词语黑名单一刀切。

## 为什么做它

很多去 AI 味提示词要么只管长文润色、不管日常对话，要么规则过重，容易把技术说明改得失去边界，或把文章改出“家人们谁懂啊”的营销号味。`natural-zh` 按四条取舍来设计：

- **日常对话与多文体写作一体**：问答、追问、报进度走主规则；工作文档、公开文章、口播、小说和改稿按需读对应参考文件，省上下文 token。
- **事实和边界排在文风前面**：不为了显得具体而编数据、编亲历，不把“可能”改成“确定”、把“计划”写成“已完成”。
- **按语境治 AI 味，不搞黑名单**：清掉空泛铺垫、假对立和套话收尾，但正常标点、转折和有信息量的表述照留。
- **支持只挑毛病与本地文件保护**：审稿时可只标问题不重写；改本地 Markdown 时保护代码块、路径、URL、front matter 和标题锚点。

## 效果对照

### 1. 同一件事，按读者换说法

已知：部分用户反馈同步慢，网络原因尚未确认。

| 用途 | 示例 |
| --- | --- |
| 日常问答 | 换个网可能有用，但现在还不能确定问题出在哪儿。 |
| 客户消息 | 您好，我们收到了部分用户关于同步变慢的反馈。方便的话，请您换个网络试试，看看速度有没有改善。 |
| 研发记录 | 部分用户反馈同步延迟。网络因素待验证，建议对比不同网络下同一文件的同步耗时。 |

### 2. 改稿去 AI 味，同时守住确定程度

- **改前**：本次更新充分彰显了团队对极致体验的不懈追求。这不仅是一次例行升级，更是工作流效率的全面跃升。它新增了 CSV 导出和快捷键搜索功能。离线模式目前计划在下个版本推出，尚未完成测试。部分内测用户反馈检索速度变快了，但我们暂时还没有跑过正式基准测试。
- **改后**：这次更新新增了 CSV 导出和快捷键搜索。离线模式计划在下个版本推出，目前还没测完。部分内测用户觉得检索变快了，但团队还没跑过正式基准测试。

删掉了空泛宣传和假对立，保留了两个已上线功能、未完成的计划，以及“主观反馈而非基准数据”的边界。

### 3. 从 `git diff` 起草变更日志，不脑补机制

- **输入 diff**：`max_jobs: 2 -> 4`、`timeout_ms: 5000 -> 15000`
- **常见 AI 脑补**：优化了任务并发调度机制，将超时容忍度提升至 15 秒，显著提升大批量任务吞吐性能。
- **natural-zh**：将 `max_jobs` 从 2 调为 4，将 `timeout_ms` 从 5000 调为 15000。

## 安装与使用

### 使用 Skills CLI（推荐）

支持 Codex、Claude Code、Cursor、OpenCode 等兼容 Agent Skills 标准的客户端：

```bash
npx skills add ppxu/natural-zh
```

也可以直接把下面这句话发给支持装 Skill 的 Agent：

```text
帮我安装这个 skill：https://github.com/ppxu/natural-zh
```

### Claude Code 插件市场

```text
/plugin marketplace add ppxu/natural-zh
/plugin install natural-zh@natural-zh
```

### 手动安装（macOS / Linux）

已安装同名 Skill 时先检查原目录，避免覆盖本地修改。手动复制或下载 [Releases](https://github.com/ppxu/natural-zh/releases/latest) 压缩包时，请保留整个 `references/` 目录。

```bash
# Codex
git clone https://github.com/ppxu/natural-zh.git ~/.agents/skills/natural-zh

# Claude Code
git clone https://github.com/ppxu/natural-zh.git ~/.claude/skills/natural-zh
```

新开会话后，可以显式调用测试：

- Codex：`$natural-zh 用两句话给客户解释同步延迟`
- Claude Code：`/natural-zh 用两句话给客户解释同步延迟`

能否自动触发由客户端和模型决定。用 Git 安装后，在对应目录执行 `git pull --ff-only` 更新。

### 网页端或规则文件直贴（ChatGPT / Claude / DeepSeek / Cursor）

如果当前工具不支持 Skill 目录，直接复制 [dist/natural-zh-lite.md](dist/natural-zh-lite.md) 里的提示词，贴进 Custom Instructions、Project Instructions、`CLAUDE.md`、`AGENTS.md` 或 `.cursor/rules`。

## 仓库结构

```text
natural-zh/
├── SKILL.md                  # 主规则：优先级、日常回复与按需路由
├── agents/openai.yaml        # Codex 显示与调用配置
├── .claude-plugin/           # Claude Code 插件与市场清单
├── references/
│   ├── work.md               # 工作沟通、周报、技术文档、变更日志、PRD、界面文字
│   ├── public.md             # 公开文章、知乎、科普、评测、社交短帖、口播演讲
│   ├── story.md              # 小说、游戏对白、诗歌与歌词
│   └── edit.md               # 五种改稿模式、8 类高频 AI 味诊察表与风格样本校准
├── dist/natural-zh-lite.md   # 网页端 / 规则文件通用直贴版
├── evals/cases.json          # 10 个覆盖日常与边界场景的回归测试题
├── scripts/validate.py       # 零依赖校验脚本（结构检查 + Markdown 保护检查）
└── tests/test_validate.py    # 校验脚本单元测试
```

只含文本规则、静态配置与本地校验脚本，无需额外 API Key。风格样本只在当前上下文内生效，Skill 不会保存个人画像。

## 本地校验与测试

修改规则或配置后运行：

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

修改本地 Markdown 文档后，也可以校验代码块、行内代码、标题、链接、表格和 front matter 是否原样保留：

```bash
python3 scripts/validate.py --check-markdown before.md after.md
```

## 参与贡献

欢迎提交真实 Bad Case、规则优化建议或 Pull Request：

- 遇到 AI 味未去掉、改丢事实或误伤正常表达，直接提 [Bad Case Issue](https://github.com/ppxu/natural-zh/issues/new?template=bad-case.yml)
- 贡献规范与提交前检查见 [CONTRIBUTING.md](CONTRIBUTING.md)
- 社区行为准则见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)，安全反馈渠道见 [SECURITY.md](SECURITY.md)

## 设计参考

感谢以下开源项目在信息保真、材料先于字数、多文体组织、风格样本校准和工程校验上的启发：

- [Humanizer-zh](https://github.com/op7418/Humanizer-zh) & [blader/humanizer](https://github.com/blader/humanizer)
- [KKKKhazix/human-writing](https://github.com/KKKKhazix/human-writing)
- [MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua)
- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)
- [woderfulmagic/humanized-chinese-writing-polisher](https://github.com/woderfulmagic/humanized-chinese-writing-polisher)

## License

[MIT](LICENSE)
