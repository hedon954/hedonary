# Generate Anthropic Blog Style Cover

[English](README.md) · 简体中文

一份用来为各类博客文章绘制**内容贴切、简洁、有原创概念的 16:9 编辑插画封面**的 Agent Skill。

受 Claude / Anthropic 部分博客封面的视觉语言启发，但不是官方 Skill，也不复制任何现成封面。

## 安装

在 Hedonary 仓库根目录执行下面的命令，会平铺并同步全部资源库 skills，包括本 skill：

```bash
make sync-skills
```

这会把本 skill 复制到 `~/.agents/skills/generate-anthropic-blog-style-cover/`。如果只安装本 skill，复制整个 `generate-anthropic-blog-style-cover/` 目录即可。

### Claude Code

`~/.claude/skills/generate-anthropic-blog-style-cover/`

### Codex

`~/.agents/skills/generate-anthropic-blog-style-cover/`

具体路径可能随工具版本和个人设置变化；按客户端当前的 Skills 安装说明调整。

## 使用方式

```
使用 generate-anthropic-blog-style-cover skill，读取我给你的文章，
为它创作一张 16:9、无标题、无 Logo 的原创博客封面。
优先突出文章最核心的矛盾或观点，而不是堆砌技术名词。
```

或者：

```
使用 generate-anthropic-blog-style-cover skill，为这篇文章提出 3 个不同的视觉隐喻，
然后分别绘制 3 张概念不同、风格统一的横版封面。
```

## 文件

- `SKILL.md`：触发条件、设计流程和交付标准。
- `references/visual-language.md`：色彩、构图、线条与反面案例。
- `references/concept-playbook.md`：从不同类型文章提炼视觉隐喻。
- `references/prompt-template.md`：通用生图提示词和编辑提示词。
- `references/quality-rubric.md`：检查清单与反馈后修改规则。

图片生成依赖 Agent 所连接的图像工具；仅安装 Skill 不会自动赋予生图能力。
