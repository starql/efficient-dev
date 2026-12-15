# efficient-dev · 高效研发工作流

**换个对话，说一句「继续推进」，让 AI 接着上次的工作做。**

上次定了什么方案？代码写到哪了？哪些地方还没测？

`efficient-dev` 让 AI 把这些信息记在项目里。下次开新对话，它会先读记录，再对照代码和测试，从没做完的地方继续。

[下载 Skill](https://github.com/starql/efficient-dev/releases/latest/download/efficient-dev.zip) · [下载练习项目](https://github.com/starql/efficient-dev/releases/latest/download/refund-demo.zip) · [查看工作流规则](https://github.com/starql/efficient-dev/blob/main/SKILL.md)

## 第一次用

**1. 安装一次。** 解压后，把整个 `efficient-dev` 文件夹放到对应目录。已有同名文件夹时，先检查有没有自己的改动。

| 工具 | 放好后应该能找到这个文件 |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/efficient-dev/SKILL.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/efficient-dev/SKILL.md` |

<details>
<summary>习惯用 Git？也可以选一条命令安装</summary>

**Codex**

```sh
git clone https://github.com/starql/efficient-dev.git ~/.agents/skills/efficient-dev
```

**Claude Code**

```sh
git clone https://github.com/starql/efficient-dev.git ~/.claude/skills/efficient-dev
```

</details>

**2. 给项目接入工作流。** 在你要开发的项目里新开对话，复制对应的一句。

**Codex**

```text
用 $efficient-dev 给当前项目接入高效工作流。复用已有进度文档，先不要改业务代码。
```

**Claude Code**

```text
/efficient-dev 给当前项目接入高效工作流。复用已有进度文档，先不要改业务代码。
```

每个项目只需接入一次。AI 会在项目规则里写明去哪里看进度。空项目可以等第一份方案确定后再建进度文件。

## 平时怎么用

| 你说 | AI 会怎么做 |
| --- | --- |
| 查看当前状态 | 只读查看，告诉你做到了哪、还差什么。 |
| 这个方案定了，先存下来 | 保存方案，在进度里留下链接，等你说开始。 |
| 继续推进 | 核对当前代码，做下一步。已经写好但没测的部分，先补验证。 |
| 今天先到这里，记下进度 | 停下开发，记下测试结果、仍需遵守的限制和下次从哪开始。 |

几件事同时在做时，可以点名说「继续做退款显示，先别动导出」。说「继续」不会额外授权提交、推送或上线。

跨仓开发时，AI 会先对齐接口和分工。工具支持并行时，独立任务可以同时做，共用的文件只交给一个人改，最后一起验证。

## 想先试试？

[下载练习项目](https://github.com/starql/efficient-dev/releases/latest/download/refund-demo.zip)，解压后单独打开 `refund-demo` 文件夹。它已经接入工作流，收款金额能正常显示，还差退款功能。

1. 在第一个对话说「查看当前状态」。AI 应该会说明已有哪两项测试、下一步做什么，文件保持不变。
2. 新开一个对话，只说「继续推进」。这次它应该能找到[上次定好的方案](https://github.com/starql/efficient-dev/blob/main/examples/refund/plan.md)，让 `-5` 分显示为 `-0.05` 元，补测试并更新进度。

练习需要 Python 3。在练习目录运行 `python3 -B -m unittest -v` 就能自己看结果。

## 换了对话，为什么还能接上？

项目里的 `AGENTS.md` 指向一份[进度文档](https://github.com/starql/efficient-dev/blob/main/examples/refund/progress.md)，进度里再链接具体方案。只在聊天里讨论过、没写下来的决定，新对话可能找不到。换电脑或分支前，记得把相关文件和代码一起同步。

如果 Claude Code 没读到项目规则，可以用 `/memory` 检查，按需在 `CLAUDE.md` 里单独加一行 `@AGENTS.md`。[查看说明](https://code.claude.com/docs/en/memory)

想检查方案链接有没有漏，或给多人协作的项目接入，可以看[接入与检查指南](https://github.com/starql/efficient-dev/blob/main/references/接入.md)。
