> 原文：https://www.superlogical.com/rex/docs/what-is-rex
> 原文版本：877a09a4868a（抓取于 2026-12-04）

# Rex 是什么

Rex 是一种新型终端。它把以 [libghostty](https://ghostty.org) 为内核构建的原生终端应用，与一个强大的多路复用器结合在一起。

你的会话运行在 Rex 服务端上，所以断开连接后会话仍在继续，任何设备都能接着会话当前的状态继续使用。你可以把服务端运行在 Mac、开发机、构建服务器或家庭实验室（homelab）上，每一台用起来都像 localhost。

从[安装 Rex](installation.md)开始。

## Rex 能做什么

**任何东西重启，都不会丢失内容。** 重启应用后，会话保持你离开时的样子，并带有完整的历史。在更新或机器重启之后重启服务端，它会恢复所有会话、标签页和窗格。支持恢复的程序（例如 Claude Code）会从中断的地方继续运行。参见[会话恢复](features/session-restore.md)。

**程序可以告诉 Rex 自己在做什么。** 通过[程序状态协议](build/program-status.md)，程序可以报告自己是在工作、在等待你、已完成还是已失败。Rex 会把这个状态显示在程序的标签页上和会话选择器中，这样你不用逐个检查，就知道哪些智能体和构建需要你处理。

**一切都可以用脚本完成。** [`rex` CLI](automate/cli.md) 可以打开会话、拆分窗格、在终端中输入并读取终端屏幕。[Lua 脚本](automate/lua-scripts.md) 能做客户端能做的任何事，包括响应[事件](automate/lua-events.md)。任何语言编写的程序都可以使用[服务端 API](automate/server-api.md)。

**智能体也可以使用 Rex。** Rex 自带一个[智能体 Skill](automate/agent-skill.md)，让 Claude Code 和 Codex 这类编码智能体可以打开标签页、在你旁边运行命令并读取结果。

**配置用 Lua 编写。** Rex 无需任何配置即可开始使用。想修改某些设置时，只需一个 [`init.lua`](customize/config.md) 就能设置[快捷键](customize/keyboard-shortcuts.md)、[按键序列](customize/key-sequences.md)和[按键模式](customize/key-modes.md)、[自定义操作](customize/actions.md)，以及哪些程序会[恢复](customize/resume-rules.md)。

## 服务端与应用

Rex 由两部分组成。

**Rex 服务端**运行你的 Shell 以及其中的程序。它保存每个终端的屏幕内容和历史，没有应用连接时也持续运行。Rex for Mac 会在你的 Mac 上为你运行一个服务端。你也可以把它安装在 [Linux](linux/installation.md)、[FreeBSD](freebsd/installation.md) 和 [Windows](windows/installation.md) 机器上，例如构建机或云虚拟机。

**Rex 客户端**连接到服务端，并显示服务端上正在运行的内容。客户端包括：

- **Rex for Mac**。
- **Rex for iOS**，用于 iPhone 和 iPad。
- **Rex for Windows**，目前处于 Alpha 测试阶段。
- **[`rex` CLI](automate/cli.md)**，脚本和智能体也会使用它。

一个客户端可以同时连接多个服务端，连接方式可以是同一台机器上的 Unix 套接字、SSH 或 Tailscale。详见[远程访问](linux/remote-access.md)。终端保存在服务端上，所以你可以关闭一个应用，在另一台设备上打开另一个应用，一切都在你离开时的位置。

## 会话、窗口和块

Rex 按以下方式组织你的工作：

- **会话**是一组相关的工作，例如一个项目。不管有没有人在看，它都会持续运行。
- **窗口**是会话内的一个标签页，用于容纳块的布局。
- **块**是窗口中的一个窗格。目前块始终是终端。

以上每一种对象都有一个永不改变的 ID，还可以有一个由你指定的标签。CLI、脚本和智能体用它们来说明自己操作的对象。参见[概念分类](automate/cli.md#概念分类)。
