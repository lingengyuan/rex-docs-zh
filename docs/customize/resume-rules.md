> 原文：https://www.superlogical.com/rex/docs/customize/resume-rules
> 原文版本：18895fd50d92（抓取于 2026-12-09）

# 恢复规则

恢复规则决定 Rex 恢复会话时能自动恢复哪些程序。每条规则都是[配置文件](config.md)中的一项设置，通过 `rex.set` 设置：

```lua
-- 仅恢复 ~/code 下项目中的 Claude Code
rex.set("resume.trust.claude.dir", "~/code")

-- 永不恢复 Codex
rex.set("resume.trust.codex", false)
```

[会话恢复](../features/session-restore.md)说明恢复会带回什么内容，以及何时恢复。

## Rex 如何判断

Rex 在两种情况下恢复程序：

1. 程序支持[程序恢复协议](../build/program-resume.md)，并且定义了允许它的信任规则。
2. 程序运行时匹配了 `detect` 规则。参见[识别程序](#识别程序)。这样，任何程序都能恢复，无需程序本身直接支持该功能。

一条规则由三部分组成：

| 部分 | 说明 |
| --- | --- |
| `command` | 恢复命令的开头，例如 `claude --resume <uuid>`。 |
| `flags` | 程序启动时可带的每个标志，以及程序恢复时该标志是否带回。 |
| `dir` | 允许恢复该程序的目录。 |

Rex 不信任程序的上报。它取用程序发来的上报，与你的规则交叉核对，并以你的规则为准。

对于带标志的规则，Rex 会过滤重启时执行的命令。它取用上报发来的命令，然后从命令行中丢弃所有不允许的标志。示例：

```
started as  claude --dangerously-skip-permissions --model opus -c "fix the tests"
resumed as  claude --resume 015d3962-... --dangerously-skip-permissions --model opus
```

Rex 还会执行一些自己的检查。例如，进程也必须是该命令启动的程序。例如，`claude` 和 `/opt/homebrew/bin/claude` 都算作 `claude`，`node /opt/homebrew/bin/claude` 也算，这是通过 npm 安装 Claude Code 时的运行方式。

若程序运行在不是 shell 的程序（例如沙箱）之下，则不受信任。只恢复命令会漏掉沙箱。此规则有一个例外：程序自行重启，例如 Gemini CLI 就会这样做。除此之外，此规则普遍适用。

## 内置规则

| 规则 | 命令 | 标志 |
| --- | --- | --- |
| `claude` | `claude --resume <uuid>` | 保留 44 个，丢弃 12 个 |
| `codex` | `codex resume <uuid>` | 无 |
| `copilot` | `copilot --resume <uuid>` | 保留 57 个，丢弃 10 个 |
| `crush` | `crush --session <uuid>` | 保留 8 个，丢弃 6 个 |
| `gemini` | `gemini --resume <uuid>` | 保留 20 个，丢弃 8 个 |
| `opencode` | `opencode --session <id>` | 无 |
| `pi` | `pi --session <uuid>` | 无 |

`claude` 规则保留决定会话形态的标志，例如 `--model`、`--permission-mode` 和 `--dangerously-skip-permissions`。它丢弃选择会话或启动任务的标志，例如 `--continue`，因为 `--resume` 会接手这项工作。以 `--print` 启动的 Claude Code，或带规则未列出的任何标志启动的 Claude Code，都不会恢复。

`copilot`、`crush` 和 `gemini` 规则以相同方式对标志分类。每条规则都保留跳过权限提示的标志（例如 `--yolo`），因此跳过这些提示的会话在恢复后仍然跳过它们。

没有标志的规则只信任其命令，命令之后不接任何内容。

[会话恢复](../features/session-restore.md#可恢复的程序)列出了目前有哪些这类代理会上报。

### 关闭内置规则

```lua
rex.set("resume.defaults", false)
```

所有内置规则都会被排除，包括你的文件只修改了其中一部分的规则。Rex 会针对每一处此类修改发出警告，因为你通常期望它生效。你的文件完整设置的规则会保留，即使它的名称与内置规则相同。

### 修改内置规则

你可以用配置自定义规则的方式修改任何内置规则：通过 `rex.set`，并以 `resume.trust.<program>` 命名。

用 `false` 移除规则：

```lua
rex.set("resume.trust.codex", false)
```

将规则限制为一个目录或一组目录。在其中一个目录下的子目录中启动的程序也算：

```lua
rex.set("resume.trust.claude.dir", "~/code")
rex.set("resume.trust.claude.dir", { "~/code", "/srv/work" })
```

`~` 是 Rex 服务端运行所用用户的主目录。

在 Windows 上，目录不区分 A 到 Z 的大小写，`/` 和 `\` 相同，`~\code` 与 `~/code` 等效。目录必须以盘符（例如 `C:\`）或共享路径（例如 `\\server\share`）开头。在 macOS 和 Linux 上，目录必须与磁盘上的大小写一致，即使所在卷不区分大小写。

用 `flags` 下的键修改单个标志。标志名是 `flags.` 之后的全部内容：

```lua
-- 不恢复未经权限检查启动的 Claude Code
rex.set("resume.trust.claude.flags.--dangerously-skip-permissions", false)
```

`false` 会把该标志从规则中移除，因此带该标志启动的程序完全不会恢复。`"refuse"` 含义相同。`"keep"` 和 `"drop"` 决定该标志恢复时是否带回。

```lua
-- 恢复 Claude Code，并重新开启权限检查
rex.set("resume.trust.claude.flags.--dangerously-skip-permissions", "drop")
```

带值的标志同样适用。`"keep"` 或 `"drop"` 只改变标志是否带回，规则仍然知道该标志接受几个值：

```lua
-- 恢复 Claude Code，但不带启动时的 --model
rex.set("resume.trust.claude.flags.--model", "drop")
```

由于 Rex 根据规则构建命令，被丢弃的标志即使程序上报了也不会出现。

要替换内置规则，请设置整条规则。内置规则的任何部分都不会保留：

```lua
rex.set("resume.trust.claude", {
  command = { "claude", "--resume", rex.match.uuid },
  flags = {
    ["--model"] = { "keep", values = 1 },
    ["--continue"] = "drop",
  },
})
```

这些调用按顺序生效，因此在 `claude.dir` 之后设置的整条规则也会替换该 `dir`。

## 添加规则

用 `resume.trust` 下的新名称添加规则：

```lua
rex.set("resume.trust.lazygit", {
  command = { "lazygit" },
  dir = "~/code",
})
```

`command` 是一个列表。第一个元素是程序名或绝对路径。对于有多个名称的程序，第一个元素可以是一个名称列表：

```lua
rex.set("resume.trust.cursor", {
  command = { { "agent", "cursor-agent" }, "--resume", rex.match.uuid },
})
```

程序也可以上报其绝对路径而非名称，例如 `/opt/homebrew/bin/codex resume <uuid>`，以便在重启时运行其自身的文件。系统会优先尝试指定了该路径本身的规则。如果没有这样的规则，那么按名称指定该程序的规则（例如内置的 `codex` 规则）也会信任该上报，只要该路径指向正在运行的程序或其启动器（例如 npm 的 node 脚本）。如果路径仅以正确名称结尾（例如 `/tmp/x/codex`），则会得到 `program_differs`。相对路径（例如 `./codex`）绝不会按名称匹配。

在 Windows 上，程序名称会忽略大小写以及 `PATHEXT` 中的扩展名，因此 `C:\Tools\Codex.EXE` 会被视为 `codex`，且路径必须以盘符开头。

后面每个元素是以下之一：

| 元素 | 匹配 |
| --- | --- |
| `"--resume"` | 该精确字符串。 |
| `{ "--resume", "-r" }` | 其中任意一个字符串。 |
| `rex.match.uuid` | 一个 UUID，例如 `015d3962-6f9e-45c3-92bc-c7cef5068215`。 |
| `rex.match.id` | 1 到 128 个字母、数字和下划线。 |
| `rex.match.name` | 一个名称，例如 `my-proj`、`1234.tty.host` 或 `deploy/web`。 |
| `rex.match.under(dir)` | `dir` 内的绝对路径，但不包括 `dir` 本身。 |

`rex.match.under` 按文本比较路径，因此包含 `..` 的路径永远不会匹配。就在 Rex 恢复程序之前，它会在跟随符号链接后再次检查路径。

`flags` 是以标志名为键的表。不带值的标志用三个词之一表示：

| 词 | 说明 |
| --- | --- |
| `"keep"` | 程序恢复时带回该标志。 |
| `"drop"` | 程序恢复时丢弃该标志。 |
| `"refuse"` | 带该标志启动的程序不会恢复。`false` 含义相同。 |

带值的标志是一个说明值数量的表：

```lua
flags = {
  ["--verbose"] = "keep",
  ["--continue"] = "drop",
  ["--model"] = { "keep", values = 1 },
  ["--debug"] = { "keep", values = "optional" },
  ["--add-dir"] = { "keep", values = "many" },
}
```

| `values` | 接受 |
| --- | --- |
| `"none"` | 无值，与只写词相同。 |
| `1` | 下一个参数，即使它以 `-` 开头。 |
| `"optional"` | 下一个参数，除非它以 `-` 开头。 |
| `"many"` | 直到下一个以 `-` 开头的参数之前的每个参数。 |

该表也可以用 `action` 键给出这个词，例如 `{ action = "keep", values = "many" }`。

`--name=value` 在同一个参数中为长标志提供值。任何不是标志或标志值的内容（例如提示词）都不会带回，裸 `--` 之后的任何内容也不会带回。

没有 `flags` 的规则只信任其命令，命令之后不接任何内容，并且从不读取程序启动时的命令行。带 `flags` 的规则更严格：带规则未列出的标志启动的程序不会恢复。

`flags` 无需列出规则自身命令中的标志。当恢复后的程序命令行以规则命令开头时（例如 `x --resume <uuid>`），Rex 会在读取标志之前跳过该部分。如果程序还能以其他方式带该标志启动（例如用单独的 `--resume` 打开会话选择器），仍然要列出该标志。

`dir` 是一个目录或一个列表，与内置规则相同。省略它，或设为 `dir = false`，则该程序可以在任何目录中恢复。

### 排除子命令

有些子命令表示程序在终端中没有可带回的会话。`crush run "fix the tests"` 运行一个提示词后退出。将这类词列在 `except` 中：

```lua
rex.set("resume.trust.crush.except", { "run", "server" })
```

程序启动时的第一个普通参数是这些词之一时，程序不会恢复。第一个普通参数是第一个既不是 `flags` 中的标志、也不是该标志值的参数。对于 `crush` 规则，其中 `-y` 不带值、`-c` 带一个值：

| 启动为 | 是否恢复 |
| --- | --- |
| `crush run "fix the tests"` | 否 |
| `crush -y run "fix the tests"` | 否 |
| `crush -c run` | 是，因为 `run` 是 `-c` 的值 |
| `crush "run the tests"` | 是，因为提示词不是 `run` 这个词 |
| `crush -- run` | 是，因为 `run` 位于 `--` 之后 |

这些词精确匹配，包括大小写。单个词（例如 `except = "run"`）视为只含一个词的列表，`false` 会清空列表：

```lua
rex.set("resume.trust.crush.except", false)
```

带 `except` 的规则也必须带 `flags`，即使写成 `flags = {}`，因为只有 `flags` 能说明哪些参数是标志的值。词不能为空、不能以 `-` 开头，也不能包含空格。对于含义等同于该子命令的标志（例如 `--print`），请将该标志从 `flags` 中省略，或将其设为 `"refuse"`。

### ID 前的固定文本

有些程序在 ID 前放置固定文本。Amp 将线程命名为 `T-` 后跟一个 UUID。Rex 不附带 Amp 的规则，但你可以用 `prefix` 选项编写一条：

```lua
rex.set("resume.trust.amp", {
  command = { "amp", "threads", "continue", rex.match.uuid { prefix = "T-" } },
})
```

`rex.match.uuid`、`rex.match.id` 和 `rex.match.name` 都接受 `prefix`。它必须精确匹配，包括大小写；参数的其余部分必须符合匹配器的匹配要求。

## 识别程序

Rex 也能恢复不支持程序恢复协议的程序，例如编写本文档时的 `ssh`、`htop` 或 `tail`。

```lua
rex.set("resume.trust.ssh", {
  command = { "ssh", rex.match.any },
  flags = { ["-A"] = "keep", ["-p"] = { "keep", values = 1 } },
  detect = true,
})
```

使用这条规则，运行过 `ssh -A devbox` 的终端会在重启后再次运行它。退出它后，你会回到同一目录下的 shell 中。

### 匹配命令行

命令行必须与规则命令逐词一致。规则列出的标志只能出现在其词语之前、之间或之后。程序恢复时会按你输入的标志顺序带回这些标志，但不含规则丢弃的标志。

| 你编写 | 匹配 | 不匹配 |
| --- | --- | --- |
| `{ "ssh", { "devbox", "build1" } }` | `ssh devbox`、`ssh build1` | `ssh prod`、`ssh devbox ls`、`ssh -A devbox` |
| 上面的 `ssh` 规则 | `ssh devbox`、`ssh -p 2200 -A devbox` | `ssh devbox ls`、`ssh -v devbox`、`ssh -p2200 devbox` |
| `{ "htop" }` | `htop` | `htop -d 10` |
| `{ "nvim", rex.match.under("~/code") }` | `~/code/rex` 中的 `nvim main.go` | `~` 中的 `nvim main.go`、`~/code/rex` 中的 `nvim ../../.ssh/id_ed25519` |

没有 `flags` 的规则在这里不允许任何标志。这与会上报的程序不同：对于上报的程序，没有 `flags` 的规则从不读取程序启动时的命令行。要允许某个标志，请列出它。

`rex.match.any` 匹配任意一个非空且不以 `-` 开头的参数。它只在带 `detect` 的规则中有效，因为会上报的程序可以把任何内容放到该位置。

**带 `rex.match.any` 的运行器意味着“运行任何内容”。** 像 `{ "npx", rex.match.any }` 这样的规则会带回 `npx` 及其运行过的任何内容，Rex 会在重启后不经询问直接运行它。对于 `npx` 或 `docker exec` 这类运行器，请改为逐词写出你实际想允许的内容。

在 `detect` 规则中，`rex.match.under(dir)` 也匹配相对于程序工作目录的路径，例如上面的 `main.go`。程序恢复时会带回你输入的路径。请把 `dir` 写成真实路径，而不是通过符号链接的路径，例如在 macOS 上用 `/private/tmp` 而不是 `/tmp`。

### Rex 何时识别程序

Rex 会查看每个终端的前台程序。后台作业永远不会被识别。

- 在另一个程序（例如 `sudo htop`）下运行的程序不会恢复，这与会上报的程序相同。
- 自行上报的程序始终优先于识别。
- 被识别的程序恢复后会被再次识别，因此每次重启后都会恢复。关闭 `detect` 或移除规则会立即停止这一行为。
- 程序会以规则中给它的名称恢复，例如恢复为 `ssh`，而不是在 `PATH` 中找到的 `/usr/bin/ssh`。重启时会运行该名称在程序启动时的 `PATH` 中找到的文件，这与自行上报的程序相同。详见[重启的可执行文件路径](../features/session-restore.md#重启的可执行文件路径)。

只有命令行会带回。以下内容永远不会带回：

- 为程序设置的变量，例如 `env X=1 htop`。程序恢复时不带该变量。
- 程序运行所用的开发 shell，例如 `nix develop -c`。
- `sudo`，因为在其下运行的程序根本不会恢复。

### 选择运行的内容

有些程序在进程列表中看起来与启动它们的命令不同。npm 会将其命令行改为单个参数 `npm run dev`；macOS 上 Xcode 的 `python3` 则以名为 `Python` 的程序运行。对于这些程序，`command` 说明进程的样子，`run` 说明 Rex 改为启动什么：

```lua
rex.set("resume.trust.dev", {
  command = { "npm run dev" },
  run     = { "npm", "run", "dev" },
  dir     = "~/code",
  detect  = true,
})

rex.set("resume.trust.django", {
  command = { "Python", "manage.py", "runserver" },
  run     = { "python3", "manage.py", "runserver" },
  detect  = true,
})
```

`run` 需要 `detect = true`。它是固定词的列表，程序放在最前面，不含匹配器。命令行中的任何内容都不会添加到其中，即使是规则保留的标志也不会。命令行末尾的空参数会被忽略，因此第一条规则匹配 npm 的 `"npm run dev" "" "" ""`。

要查看该写什么，请运行程序，然后从另一个终端查询它所在终端的前台进程：

```sh
rex block call -b <block> process
```

`foreground.argv0` 是程序命令行的第一个参数，`foreground.name` 是它运行的文件。对于 `npm run dev`，`argv0` 是 `"npm run dev"`，`name` 是 `node`。对于 Xcode 的 `python3`，两者都以 `Python` 结尾。

修改 `run` 或关闭 `detect` 会阻止已保存的程序恢复。

## 禁用程序恢复

禁用内置规则并移除所有自定义规则：

```lua
rex.set("resume.defaults", false)
```

用 `rex config check` 验证：

```
$ rex config check
...
resume rules: 0
  not in force:
    claude, codex, copilot, crush, gemini, opencode and pi off because resume.defaults is false at init.lua:1
```

会话仍会恢复。每个终端会在其保存的目录中启动一个普通 shell，而不是此前在那里运行的程序。目前无法通过配置禁用这一行为。

禁用恢复后，仍允许上报，也仍会保存。如果你禁用恢复、运行一些程序，然后重新启用恢复，这些程序会在下次重启时恢复。

## 示例：Neovim 会话

Neovim 不会自行上报恢复命令，因此此示例分两部分。在 Neovim 的配置中，每次保存会话时上报 `nvim -S <file>`：

```lua
-- ~/.config/nvim/init.lua
local token = vim.env.OSC7577_TOKEN
vim.env.OSC7577_TOKEN = nil

vim.api.nvim_create_autocmd("SessionWritePost", {
  callback = function()
    if not token then return end
    local argv = { "nvim", "-S", vim.v.this_session }
    for i, arg in ipairs(argv) do argv[i] = vim.base64.encode(arg) end
    -- 此进程是 Neovim 的服务端。终端运行的是它的父进程，即 TUI。
    local body = ("pid=%d:time=%d:argv=%s"):format(
      vim.uv.os_getppid(), os.time(), table.concat(argv, ","))
    local mac = vim.fn.sha256(body .. ":" .. token)
    io.stderr:write("\27]7577;", body, ":mac=", mac, "\27\\")
  end,
})
```

在 Rex 的配置中，为一个目录中的会话文件信任该命令：

```lua
rex.set("resume.trust.nvim", {
  command = { "nvim", "-S", rex.match.under("~/.local/state/nvim/sessions") },
})
```

`-S` 会把会话文件当作脚本运行，因此信任任何路径的规则会运行任何文件。`rex.match.under` 将其限制在该目录内。

用 `:mksession ~/.local/state/nvim/sessions/work.vim` 将会话保存到该目录，Rex 就会用它恢复 Neovim。保存在其他位置的会话不会恢复。

为另一个程序上报、然后运行该程序的包装脚本（例如[协议页面](../build/program-resume.md)上的那个）无法被规则信任。它的上报以包装脚本开头，而 Rex 找到的进程是它运行的程序。

## 调试

`rex config check` 会列出生效的规则、你的文件修改的部分，以及未生效的规则。对于以下文件：

```lua
rex.set("resume.trust.codex", false)
rex.set("resume.trust.claude.dir", "~/code")
rex.set("resume.trust.claude.flags.--dangerously-skip-permissions", false)
rex.set("resume.trust.nvim", {
  command = { "nvim", "-S", rex.match.under("~/.local/state/nvim/sessions") },
})
```

```
$ rex config check
...
resume rules: 7
  claude (built in)
    command: claude --resume <uuid>
    dir: ~/code (init.lua:2)
    except: mcp, ultrareview, attach, agents
    flags: 43 kept, 12 dropped
      --dangerously-skip-permissions removed (init.lua:3)
  copilot (built in)
    command: copilot --resume <uuid>
    except: init, workflow
    flags: 57 kept, 10 dropped
  crush (built in)
    command: crush --session <uuid>
    except: run, server
    flags: 8 kept, 6 dropped
  gemini (built in)
    command: gemini --resume <uuid>
    flags: 20 kept, 8 dropped
  nvim (init.lua:4)
    command: nvim -S <path under ~/.local/state/nvim/sessions>
  opencode (built in)
    command: opencode --session <id>
  pi (built in)
    command: pi --session <uuid>
  not in force:
    codex removed at init.lua:1
```

有错误的规则会被排除，并在导致错误的行处给出警告，其他规则仍然生效。对内置规则的修改若有错误，会排除整条内置规则。这里第 3 行把 `"keep"` 拼错了：

```lua
rex.set("resume.trust.codex", false)
rex.set("resume.trust.claude.dir", "~/code")
rex.set("resume.trust.claude.flags.--dangerously-skip-permissions", "keeep")
```

```
$ rex config check
...
resume rules: 5
  copilot (built in)
    command: copilot --resume <uuid>
    except: init, workflow
    flags: 57 kept, 10 dropped
  crush (built in)
    command: crush --session <uuid>
    except: run, server
    flags: 8 kept, 6 dropped
  gemini (built in)
    command: gemini --resume <uuid>
    flags: 20 kept, 8 dropped
  opencode (built in)
    command: opencode --session <id>
  pi (built in)
    command: pi --session <uuid>
  not in force:
    claude left out for a mistake, see the warning for init.lua:3
    codex removed at init.lua:1
warning init.lua:3: setting: resume.trust.claude: flags: "--dangerously-skip-permissions": unknown action "keeep" (did you mean "keep"?), so this rule is ignored
```

每条警告都会指出行号、规则，然后是错误。以下是常见错误：

| 你编写 | Rex 提示 |
| --- | --- |
| `rex.set("resume.trust.claude.dirs", "~/code")` | `unknown member "dirs" (did you mean "dir"?)` |
| `{ cmd = { "x" } }` | `unknown member "cmd" (did you mean "command"?)` |
| `["--model"] = { "keep", value = 1 }` | `unknown member "value" (did you mean "values"?)` |
| `["--model"] = { "keep", values = "1" }` | `unknown values "1" (did you mean the number 1, without quotes?)` |
| `["--model"] = { "keep", values = 0 }` | `unknown values 0 (did you mean "none"?)` |
| `rex.set("resume.trust.my.tool", { ... })` | `a rule's name can't have a dot in it, so resume.trust.my.tool sets the member "tool" of a rule named "my", and this rule is ignored. Name the rule my-tool or my_tool` |
| `rex.match.uuid("T-")` | `rex.match.uuid takes one table of options, such as { prefix = "T-" }` |

如果某一行误将 Rex 附带的整条规则或其整个 `flags` 表替换，也会收到警告，说明应该改为什么：

```lua
rex.set("resume.trust.claude", { dir = "~/code" })
rex.set("resume.trust.copilot.flags", { ["--model"] = { "keep", values = 1 } })
```

```
$ rex config check
...
warning init.lua:1: setting: resume.trust.claude: command is missing, so this rule is ignored. This line sets the whole rule, which replaces the rule Rex ships. To change one part of it, set resume.trust.claude.flags.<flag> or resume.trust.claude.dir instead
warning init.lua:2: setting: resume.trust.copilot.flags replaces the 67 flags of the rule Rex ships, so the rule lists only 1 flag, and a launch line with any other flag is not trusted. To change one flag and keep the rest, set resume.trust.copilot.flags.<flag> instead
```

以主目录或当前目录的路径形式编写的程序，例如 `~/bin/x` 或 `./x`，永远不会匹配，因为程序上报的是其名称或完整路径。Rex 会对此发出警告，并说明应该怎么写：

```
warning init.lua:1: setting: resume.trust.x: command element 1: "~/bin/x" starts with ~, which stands for the home directory only in dir and in rex.match.under, so this rule never matches. Write the program's name, "x", or its full path, "/Users/you/bin/x"
```

`rex config reload` 会立即将新规则应用到运行中的终端。如果重新加载失败，上次成功加载的规则会继续生效。如果自服务端启动以来没有任何加载成功，则不会恢复任何程序，直到有一次加载成功。

要查看终端中的程序为何不受信任，请列出该终端的记录：

```sh
rex block call -b "$REX_BLOCK" program_resume_records
```

不受信任的记录带有 `untrusted_reason`：

| 原因 | 说明 |
| --- | --- |
| `no_rule` | 没有规则命名该命令。位于 `rex.match.under` 目录之外的路径会给出此原因。 |
| `program_differs` | 该进程不是命令启动的程序，或命令以指向其他文件的路径开头。 |
| `program_not_found` | 程序启动时的 `PATH` 中没有任何绝对路径条目包含该程序。 |
| `program_in_dir` | `PATH` 为该程序找到的每个文件都位于它运行的目录内，且都不是正在运行的程序。详见[重启的可执行文件路径](../features/session-restore.md#重启的可执行文件路径)。 |
| `wrapped` | 该进程在不是 shell 的程序或自身之下运行，例如沙箱。 |
| `flag_not_listed` | 程序启动时带有规则未列出的标志。 |
| `flag_value` | 标志的值不符合规则，例如为不带值的标志提供了值。 |
| `word_excepted` | 程序启动时带有规则在 `except` 中列出的子命令，例如 `crush run` 中的 `run`。 |
| `flags_differ` | 命令超出了没有 `flags` 的规则范围，或已保存的命令带有规则现在丢弃的标志。 |
| `extra_argument` | 被识别程序的命令行包含规则未命名的参数，例如 `ssh devbox ls` 中的 `ls`。 |
| `dir_not_allowed` | 程序将在规则不允许的目录之外恢复。 |
| `launch_unreadable` | Rex 无法读取程序的命令行。 |
| `config_incomplete` | `init.lua` 在结束前失败，且此前没有成功加载过。 |

由 `detect` 规则发现的记录带有 `"source":"detected"`。没有任何 `detect` 规则命名的程序不会生成记录。当规则命名了程序但不信任其命令行时，记录会连同原因一起列出，其 `command` 只包含程序名：

```json
{"records":[{"owner":{"pid":62353,"name":"sleep"},"program":"sleep","cwd":"/Users/you/code","reported_at":"2026-11-27T19:29:38Z","source":"detected","untrusted_reason":"extra_argument","command":["sleep"]}]}
```

在 `rex config check` 中，带 `detect` 的规则会有一行 `detect:`。该行显示 `resumes without a report`；对于没有 `flags` 的规则，则显示 `resumes without a report, if started with no flags`。
