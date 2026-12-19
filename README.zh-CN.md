# Hedonary

[English](README.md) · 简体中文

<img src="./assets/imgs/slogon.png" alt="Hedonary" width="500" style="center"/>

[资源库](library/README.zh-CN.md) · [Skills](skills/README.zh-CN.md) · [Swift macOS 应用模板](library/templates/swift-macos-app-template)

## 同步资源库 Skills

`library/skills` 按分类存放 skills。Agent 客户端读取的是平铺目录。在仓库根目录执行：

```bash
make sync-skills
```

第一次运行会创建 `.venv`，并安装 [Rich](https://github.com/Textualize/rich) 来绘制结果表格。

这会把每个含有 `SKILL.md` 的 skill 平铺到 `~/.agents/skills/<skill-name>/`。如果目标 skill 已存在且内容不同，命令会停止并报告冲突。需要覆盖这些目标 skill 时执行：

```bash
make sync-skills FORCE=1
```
