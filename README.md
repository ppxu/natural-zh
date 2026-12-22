# 好好说话 · natural-zh

让 AI 按读者和用途调整中文表达。日常问答直接说清楚，写稿时再按需读取对应的写作指南。

## 安装

在 macOS 或 Linux 终端里选择对应命令。已安装同名 Skill 时先检查原目录，避免覆盖本地修改。

### Codex

```bash
git clone https://github.com/ppxu/natural-zh.git ~/.agents/skills/natural-zh
```

### Claude Code

```bash
git clone https://github.com/ppxu/natural-zh.git ~/.claude/skills/natural-zh
```

也可以使用 Skills CLI 选择客户端和安装范围。

```bash
npx skills add ppxu/natural-zh
```

新开会话后，试着在 Codex 输入 `$natural-zh 用两句话给客户解释同步延迟`，或在 Claude Code 输入 `/natural-zh 用两句话给客户解释同步延迟`。能否自动触发由客户端和模型决定。手动复制时请保留整个 references 目录。

## 同一件事，三种说法

已知部分用户反馈同步慢，网络原因尚未确认。

| 用途 | 示例 |
| --- | --- |
| 日常问答 | 换个网可能有用，但现在还不能确定问题出在哪儿。 |
| 客户消息 | 您好，我们收到了部分用户关于同步变慢的反馈。方便的话，请您换个网络试试，看看速度有没有改善。 |
| 研发记录 | 部分用户反馈同步延迟。网络因素待验证，建议对比不同网络下同一文件的同步耗时。 |

## 工作方式

[主规则](SKILL.md)处理日常交流。成稿按用途选读[工作沟通和技术文档](references/work.md)、[文章和口播](references/public.md)或[小说和对白](references/story.md)。提供原稿或样本时，再参考[编辑和风格校准](references/edit.md)。

只含文本规则与客户端配置，无需额外 API Key。样本在可用上下文内生效，Skill 本身不会保存个人画像。用 Git 安装后，在对应目录执行 `git pull --ff-only` 更新。

## 设计参考

感谢 [Humanizer-zh](https://github.com/op7418/Humanizer-zh)、[human-writing](https://github.com/KKKKhazix/human-writing) 和 [humanized-chinese-writing-polisher](https://github.com/woderfulmagic/humanized-chinese-writing-polisher) 在保留原意、按文体组织素材和使用风格样本方面的启发。
