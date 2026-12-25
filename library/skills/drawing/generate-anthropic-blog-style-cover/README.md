# Generate Anthropic Blog Style Cover

English · [Simplified Chinese](README.zh-CN.md)

An agent skill for drawing **content-specific, simple, originally conceived 16:9 editorial illustration covers** for blog articles.

It is inspired by the visual language of some Claude / Anthropic blog covers. It is not an official skill, and it does not copy any existing cover.

## Install

From the Hedonary repository root, flatten and sync every library skill, including this one:

```bash
make sync-skills
```

That copies this skill to `~/.agents/skills/generate-anthropic-blog-style-cover/`. To install only this skill, copy the whole `generate-anthropic-blog-style-cover/` directory.

### Claude Code

`~/.claude/skills/generate-anthropic-blog-style-cover/`

### Codex

`~/.agents/skills/generate-anthropic-blog-style-cover/`

Exact paths can vary with the tool version and local settings. Follow the current Skills install instructions for the client.

## Usage

```
Use the generate-anthropic-blog-style-cover skill, read the article I give you,
and create an original 16:9 blog cover with no title and no logo.
Lead with the article's core conflict or argument, not a pile of technical nouns.
```

Or:

```
Use the generate-anthropic-blog-style-cover skill to propose 3 different visual
metaphors for this article, then draw 3 landscape covers that share one style
and carry different meanings.
```

## Files

- `SKILL.md`: trigger conditions, design process, and delivery standard.
- `references/visual-language.md`: color, composition, line, and counterexamples.
- `references/concept-playbook.md`: how to distill a visual metaphor from different kinds of articles.
- `references/prompt-template.md`: general image prompts and edit prompts.
- `references/quality-rubric.md`: review checklist and revision rules after feedback.

Image generation depends on the image tools available to the agent. Installing the skill does not by itself grant image-generation ability.
