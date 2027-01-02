> 原文：https://www.superlogical.com/rex/docs/preview/features/session-restore
> 原文版本：ac8b9d351798（抓取于 2027-01-02）

# 会话恢复

重启 Rex 客户端（例如 Rex for Mac、Windows 或 iOS）时，它会按原样恢复所有会话，并保留完整历史。原因是所有这些状态都由 Rex 服务端保存。

重启 Rex 服务端时，它会恢复所有会话、标签页和窗格，并保留其标签。窗格中的程序按以下三种方式之一重启：

1. 如果程序支持[程序恢复协议](../../build/program-resume.md)，Rex 将重启该程序。
2. 如果该程序由一条基于检测的[恢复规则](../../customize/resume-rules.md#识别程序)指定，Rex 将重启该程序。
3. 否则，Rex 将在服务端上次退出时所在的工作目录中重启 Shell。

## 可恢复的程序

任何支持[程序恢复协议](../../build/program-resume.md)的程序都可以恢复。还必须同时配置一条主动启用的[信任规则](#更改恢复的内容)。

程序恢复协议仍很新，因此 Rex 为部分程序提供了内置支持：

| 程序 | 是否恢复 | 原因 |
| ----------- | ------- | -------------------------------------------- |
| Claude Code | 是 | Rex 的钩子会上报会话。 |
| Codex | 否 | Rex 自带规则，但尚无程序上报。 |
| OpenCode | 否 | Rex 自带规则，但尚无程序上报。 |
| Pi | 1.6.1 之后 | Pi 从 1.6.1 之后的第一个版本起自行上报。 |
| Gemini CLI | 否 | Rex 自带规则，但尚无程序上报。 |
| Copilot CLI | 否 | Rex 自带规则，但尚无程序上报。 |
| Crush | 否 | Rex 自带规则，但尚无程序上报。 |

在[恢复规则](../../customize/resume-rules.md#示例neovim-会话)页面可以看到一个示例：用不到 20 行 Neovim Lua 配置让 Neovim 恢复。

从不上报的程序（如 `ssh` 或 `htop`）也可以恢复，方法是编写一条使用 `detect` 的规则。参见[识别程序](../../customize/resume-rules.md#识别程序)。

### Claude Code 的恢复

Claude Code 会回到同一个窗格、同一个对话，并附带规则保留的标志，例如 `--model opus`。退出后，你会回到同一目录下的 Shell 中。

恢复后的 Claude Code 使用新终端的环境启动，而不是它原来的环境。启动前手动导出的变量会丢失。

恢复 Claude Code 需要：

- `rex skill setup` 安装的钩子。参见[设置智能体](../../automate/agent-skill.md#设置智能体)。该钩子告诉终端如何重新启动会话。
- 一条信任该命令的[信任规则](#更改恢复的内容)。Rex 为 Claude Code 自带一条。
- Rex 可用于启动程序的 Shell：bash、zsh、fish、nushell、sh、ash、dash、ksh、mksh、oksh、pdksh 或 yash。

在 Windows 上，支持的 Shell 见[终端与 Shell](../windows/running.md#终端与-shell)。

### Pi 的恢复

Pi 从 1.6.1 起内置支持程序恢复协议，Rex 自带一条信任它的规则。Pi 会回到同一个会话，但不保留启动时的标志。

如果将 Pi 的会话保存在其他目录，请为它添加一条规则。参见[恢复规则](../../customize/resume-rules.md#添加规则)。

## 更改恢复的内容

信任规则决定 Rex 恢复哪些程序。这仍要求程序*上报*其恢复命令。在 [init.lua](../customize/config.md) 中修改：

```lua
rex.set("resume.defaults", false)
```

关闭 Rex 自带的所有规则。会话仍会恢复，但不会恢复任何程序。

```lua
rex.set("resume.trust.codex", false)
```

移除 Codex 的规则，其他规则继续生效。

```lua
rex.set("resume.trust.claude.dir", "~/code")
```

仅当 Claude Code 在 `~/code` 或其子目录中运行时才恢复。

```lua
rex.set("resume.trust.claude.flags.--dangerously-skip-permissions", false)
```

停止恢复带 `--dangerously-skip-permissions` 启动的 Claude Code。它不会让 Claude Code 在不带该标志的情况下恢复。规则不再列出该标志，因此 Rex 不信任带该标志的任何命令。

```lua
rex.set("resume.trust.claude.flags.--dangerously-skip-permissions", "drop")
```

恢复 Claude Code 时去掉 `--dangerously-skip-permissions`，让恢复后的会话重新具有权限检查。

`rex config check` 会列出生效的规则和已关闭的规则。更改在服务端重新加载配置后生效。规则支持的所有功能参见[恢复规则](../../customize/resume-rules.md)。

## 重启时的可执行文件路径

有三种情况决定重启时可执行文件的路径：

1. **程序上报了绝对路径。** 这种情况下，Rex 会校验该路径是否指向正在运行的进程（即仅在校验时跟随符号链接）。校验通过后，Rex 会保存并执行该路径。

2. **Rex 中的信任规则使用了绝对路径。** 这种情况下，Rex 会直接使用该路径。

3. **上报的是裸名称（如 `claude`）。** 这会使用下文详述的 `PATH` 查找。

无论哪种情况，你都可以在程序恢复记录中查看可执行文件路径。如果设置了 `program_path`，则使用该路径；否则使用 `command` 的第一个元素（绝对路径）。

```json
{"records":[{"owner":{"pid":81022,"name":"codex"},"program":"codex","program_path":"/opt/homebrew/bin/codex","cwd":"/Users/you/code/app","reported_at":"2026-12-07T18:02:11Z","chosen":true,"trusted":true,"rule":"codex","command":["codex","resume","019a2f7e-5b1c-7d3e-9f40-6a8b2c1d0e57"]}]}
```

对于裸名称（上述情况 3），Rex 会在启动该程序时的 `PATH` 中查找该名称。Rex 会在进程派生时记录环境变量，并使用该值。

非绝对路径的 `PATH` 条目（例如 `.`）会被跳过。在 Windows 上，查找过程会像 `cmd.exe` 一样尝试 `PATHEXT`，但绝不会查找当前目录。由 [`detect` 规则](../../customize/resume-rules.md#识别程序)发现的程序也以相同方式查找。

## 程序无法恢复时

程序无法恢复时，其窗格会变为普通 Shell，仍位于同一目录，就像没有保存过该程序。出现这种情况的原因包括：

- 重启时生效的规则不信任该命令，例如你移除了规则，或移除或丢弃了命令使用的某个标志。
- `init.lua` 在加载完成前因错误停止。在完整加载之前，Rex 不信任任何内容。
- 程序上报了目录，而该目录已不存在。
- Rex 已经尝试恢复过同一个已保存程序一次，例如在崩溃之前。它不会尝试第二次。
- 你的 Shell 不是 Rex 可用于启动程序的那类 Shell。
- 该服务端上的程序恢复已关闭，因为它以 root 身份运行，或在 Windows 上以 SYSTEM 身份运行。

- 已[保存的程序文件](#重启时的可执行文件路径)已被移除（例如程序已卸载），或者无法再运行。Rex 绝不会回退到程序名称。

有些程序永远不会被保存，因此重启后不会恢复任何内容：

- 程序运行在另一个非 Shell 的程序之下，例如沙箱。单独运行它会漏掉沙箱。
- 该次运行没有可恢复的会话，例如 `claude -p`。
- 你退出了程序。程序退出约 2 秒后，其记录会消失。
- 服务端停止时，没有任何规则信任它。

- Rex 未能为该程序名称找到可信任的文件。参见[重启时的可执行文件路径](#重启时的可执行文件路径)。

## 关闭会话恢复

要在启动服务端时不使用已保存的会话，传入 `--restore=false`：

```sh
rex server run --restore=false
```

此时服务端既不恢复也不保存任何内容，因此已保存的会话仍会保留，供下次不带该标志启动时使用。

要删除已保存的会话，请使用 `--discard` 停止服务端。下次启动时将从零开始：

```sh
rex server stop --discard
```

若服务端启动时指定了 `--state-dir`，请同样传入该选项。

## 状态的保存位置

服务端将会话保存在其状态目录下的 `servers/<id>/snapshot`：

| 服务端 | 状态目录 |
| ---------------------------------- | ----------------------------------- |
| Linux、FreeBSD 上的个人服务端 | `~/.local/state/rex`，或 `$XDG_STATE_HOME/rex` |
| macOS 上的个人服务端、Mac 应用 | `~/Library/Application Support/rex` |
| Windows | `%LocalAppData%\rex` |
| 共享服务端 | `/var/lib/rex`，或 FreeBSD 上的 `/var/db/rex` |
| `rex server run --state-dir DIR` | `DIR` |

在 Linux、macOS 和 FreeBSD 上，只有服务端运行所用的账户可以读取已保存的文件。文件权限为 `0600`，目录权限为 `0700`。在共享服务端上，该账户是 `rex`。

**保存的命令可能包含机密信息。** Rex 以明文保存重启时运行的命令，包括规则保留的所有标志，例如传给 Claude Code 的系统提示词。未来在有可用的密钥存储来源时，我们计划加密这些文件。

## 调试

要查看终端会恢复哪些内容，可在该终端内列出其记录：

```sh
rex block call -b "$REX_BLOCK" program_resume_records
```

```json
{"records":[{"owner":{"pid":96556,"name":"2.1.332"},"program":"claude","program_path":"/Users/you/.local/bin/claude","cwd":"/Users/you/Developer/superlogical/rex-docs","reported_at":"2026-11-25T22:31:28Z","chosen":true,"trusted":true,"rule":"claude","command":["claude","--resume","4394937c-b07a-4bd5-b6d0-034e7091ff1f","--model","opus"]}]}
```

`chosen` 是重启时会恢复的记录，`trusted` 表示是否有规则信任它。对于受信任的记录，`command` 是重启时运行的命令。如果程序上报的是其他内容，例如规则会丢弃的某个标志，记录还会包含 `reported_command`，即程序发送的原始命令。

`program_path` 是重启时为该命令的程序[运行的文件](#重启时的可执行文件路径)。

不受信任的记录则包含 `untrusted_reason`：

| 原因 | 含义 |
| ------------------- | ------------------------------------------------------------ |
| `no_rule` | 没有规则命名该命令。 |
| `dir_not_allowed` | 程序运行在规则允许的目录之外。 |
| `flag_not_listed` | 程序启动时带有规则未列出的标志。 |
| `flag_value` | 规则列出的某个标志的值不符合规则。 |
| `word_excepted` | 程序启动时带有规则在 `except` 中列出的子命令，例如 `crush run` 中的 `run`。 |
| `extra_argument` | 被识别程序的命令行包含规则未命名的参数。 |
| `flags_differ` | 命令超出了没有 `flags` 的规则范围，或已保存的命令带有规则现在丢弃的标志。 |
| `program_differs` | 上报该记录的进程不是命令启动的程序，或者上报的路径指向另一个文件。 |
| `program_not_found` | 程序 `PATH` 中的绝对路径条目均不包含该程序。 |
| `program_in_dir` | `PATH` 为该程序找到的所有文件均位于其运行目录内，且都不是正在运行的程序。 |
| `wrapped` | 程序在另一个不是 Shell 的程序之下运行。 |
| `launch_unreadable` | Rex 无法读取程序的启动方式。 |
| `config_incomplete` | `init.lua` 在加载完成前因错误停止。 |

空列表表示终端中没有任何程序上报，或上报过的程序已经退出。

重启后，服务端日志会说明它对每个已保存程序做了什么。日志只记录程序名称，绝不记录命令：

```
2026/11/25 14:36:10 INFO  terminal: resuming saved program command="rex server run" program=claude rule=claude
2026/11/25 14:38:27 INFO  terminal: not resuming saved program, starting a shell command="rex server run" program=claude reason=not_trusted trust_reason=no_rule rule=""
```

`reason` 是 `not_trusted`、`settings_incomplete`、`dir_gone`、`program_gone`、`program_unusable`、`already_tried`、`shell_unsupported`、`program_resume_off` 或 `unknown_source` 之一，后者表示较新版本的 Rex 保存该程序的方式无法由当前版本检查。`program_gone` 表示已保存的程序文件已不存在（通常是因为程序已卸载），`program_unusable` 表示文件存在但无法运行。从未保存的程序不会记录任何内容。

对于由 `rex server start` 或 Mac 应用启动的服务端，使用 `rex server logs` 读取日志。对于 systemd 用户服务，运行 `journalctl --user -u rex`。共享服务端参见[日志](../linux/shared-server.md#日志)，Windows 上参见[日志](../windows/running.md#日志)。
