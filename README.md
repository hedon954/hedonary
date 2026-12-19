# Hedonary

English · [Simplified Chinese](README.zh-CN.md)

<img src="./assets/imgs/slogon.png" alt="Hedonary" width="500" style="center"/>

[Library](library/README.md) · [Skills](skills/README.md) · [Swift macOS app template](library/templates/swift-macos-app-template)

## Sync library skills

`library/skills` stores skills in category folders. Agent clients load a flat directory. From the repository root:

```bash
make sync-skills
```

The first run creates `.venv` and installs [Rich](https://github.com/Textualize/rich) for the result table.

This flattens each skill that contains `SKILL.md` into `~/.agents/skills/<skill-name>/`. If a destination skill already exists and differs, the command stops and reports the conflict. Overwrite those destination skills with:

```bash
make sync-skills FORCE=1
```
