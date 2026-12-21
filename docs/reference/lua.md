> 原文：https://www.superlogical.com/rex/docs/reference/lua
> 原文版本：33fac611b2ec（抓取于 2026-12-21）

# Rex Lua API

本页列出 Rex 提供的完整 Lua API。Rex 仅向全局 `rex` 表添加 API。Rex 运行 Lua 5.1 并提供完整的标准库，包括 `io`、`os` 和 `require`。唯一的例外是 `io.popen` 和 `os.execute`，调用它们会引发错误。请改用 [`rex.exec`](#rexexecargv-opts) 运行命令。

## 各函数的适用环境

Rex 在两个地方运行 Lua：配置文件和脚本。下文中的每个函数均标明了其适用环境：

| 标签 | 说明 |
| --- | --- |
| <span class="api-tag">Config</span> | 在[配置文件](../customize/config.md)中生效。 |
| <span class="api-tag">Script</span> | 在通过 [`rex do`](../automate/lua-scripts.md) 运行的脚本中生效。 |
| <span class="api-tag">Config <span class="when">at load</span></span> | 仅在加载时（文件自顶向下运行期间）生效。两种标签均可依此限定。 |
| <span class="api-tag">Config <span class="when">later</span></span> | 仅在后续阶段（在操作内部、绑定到按键的函数内或事件处理程序中）生效。 |

若函数无法正常工作，其限制说明会标注在对应函数文档的开头。

| 函数 | 配置（加载时） | 配置（后续） | 脚本（加载时） | 脚本（后续） |
| --- | --- | --- | --- | --- |
| `rex.bind`, `rex.unbind` | 是 | 仅函数 | 无效果 | 无效果 |
| `rex.mode`, `rex.bindings`, `rex.modes` | 是 | 错误 | 无效果 | 错误 |
| `rex.action` | 是 | 错误 | 是 | 错误 |
| `rex.host` | 是 | 错误 | 无效果 | 错误 |
| `rex.set` | 是 | 错误 | 无效果 | 错误 |
| `rex.match.*` | 是 | 是 | 是 | 是 |
| `rex.on` | 警告 | 错误 | 是 | 错误 |
| `rex.call`, `rex.session.*`, `rex.block`, `rex.block.call` | 失败 | 是 | 是 | 是 |
| `rex.invoke` | 警告 | 是 | 是 | 是 |
| `rex.client.queue` | 错误 | 仅操作 | 是 | 是 |
| `rex.client.*` | 失败 | 是 | 是 | 是 |
| `rex.ui.*` | 失败 | 仅操作 | 无效果 | 无效果 |
| `rex.exec`, `rex.exec.start` | 是 | 是 | 是 | 是 |
| `rex.exec.session` | 失败 | 是 | 是 | 是 |
| `rex.layout.*`, `rex.json.*` | 是 | 是 | 是 | 是 |
| `rex.log` | 是 | 是 | 是 | 是 |
| `rex.sleep`, `rex.wait`, `rex.stop` | 缺失 | 缺失 | 是 | 是 |
| `rex.after`, `rex.every` | 缺失 | 缺失 | 是 | 是 |
| `rex.args`, `rex.session_id`, `rex.block_id`, `rex.client_id` | 缺失 | 缺失 | 是 | 是 |

- **无效果（No effect）** 表示调用被接受但不会产生任何实际作用。脚本中的按键绑定和主机定义绝不会进入按键映射或服务端。
- **缺失（Missing）** 表示该名称为 `nil`。调用它会报错，因此在两处共享的文件应先检查其是否存在。
- **失败（Fails）** 表示调用返回 `nil` 和错误消息，并作为警告报告。

## Lua 在哪里运行

| Lua | 运行于 | API 调用发往 |
| --- | --- | --- |
| 配置文件 | 加载该文件的服务端所在的机器。 | 拥有操作所属会话的服务端。 |
| 脚本 | 运行 `rex do` 的机器。 | `rex do` 连接的服务端。 |

Rex for Mac 和 Rex for Windows 在本地客户端上，从各自自带服务端的配置文件运行每个操作，即使当前聚焦的会话位于远程主机。这与上表所述一致，因为这些服务端加载各自的配置文件；不过它们随客户端一起分发，因此这里明确说明。

Rex for iOS 没有自带服务端，因此在拥有该会话的服务端上，从该服务端的配置文件运行操作。同样，这与上表所述一致。

## 按键绑定

参见[快捷键](../customize/keyboard-shortcuts.md)、[按键序列](../customize/key-sequences.md)和[按键模式](../customize/key-modes.md)。

### `rex.bind(key, action[, args])`

按名称将按键绑定到操作。`args` 是传递给该操作的可选参数表。

```lua
rex.bind("cmd+d", "pane.split", { direction = "right" })
```

`key` 可以是单个按键、用 `>` 编写的序列，或带有模式前缀和斜杠的任一种形式。

### `rex.bind(key, fn)`

将按键绑定到以 `fn(ctx, ev)` 形式调用的 Lua 函数。返回 `true` 将按键标记为已处理。不允许在模式中使用。

`ctx` 是操作的 `run` 函数所接收的同一个表，其中 `ctx.origin` 设置为 `key`。`ctx.client_id` 是按下该按键的客户端。

`ev.keybinding` 为所按下的按键。对于按键序列，`ev.prefix` 为其前面的按键列表。

### `rex.unbind(key[, target])`

移除本文件以及客户端默认设置中该按键的绑定。返回其移除的本文件绑定数量。

`target` 为操作名称或函数，用于将移除限制在具有该目标的操作绑定中。`rex.unbind("mode/key")` 还会阻止该按键在该模式下触发。

### `rex.unbind{ mode = name }`

移除整个模式：包括其绑定、被阻止的按键以及其选项。

### `rex.unbind(binding)`

根据 `rex.bindings` 返回的表移除单个绑定。返回 1。

### `rex.mode(name[, options])`

声明一个模式并设置其选项。唯一的选项是 `exclusive`，这是一个布尔值，默认为 `false`。

### `rex.bindings([filter])`

按顺序返回此文件及其引入的文件目前为止所创建的绑定。`filter` 是一个可选表，可包含 `key`、`mode` 和 `action` 中的任意字段。

每个绑定都是一个表：

| 字段 | 说明 |
| --- | --- |
| `key` | 按键或按键序列，不包含其模式。 |
| `mode` | 模式，或为 `nil`。 |
| `action` | 操作名称；函数绑定时为 `nil`。 |
| `fn` | 函数；操作绑定时为 `nil`。 |
| `args` | 参数表，或为 `nil`。 |
| `source` | 绑定的来源位置，例如 `keys.lua:3`。 |

### `rex.modes()`

返回目前声明或绑定的所有模式，每个模式为一个包含 `name`、`exclusive` 和 `source` 的表。

## 操作

参见[自定义操作](../customize/actions.md)。

### `rex.action{ ... }`

定义一个操作。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `name` | string | 必需。由小写字母、数字和下划线组成。 |
| `title` | string | 必需。显示在命令面板中。 |
| `run` | function | 必需。调用形式为 `run(ctx, args)`。 |
| `description` | string | 较详细的说明。 |
| `category` | string | 命令面板中的分组类别。默认为 `Actions`。 |
| `keywords` | string | 用于搜索的附加关键字。 |
| `args` | table | 参数类型或 JSON Schema。 |
| `repeats` | boolean | 按住按键时是否重复运行。 |

`args` 类型包括 `string`、`number`、`integer`、`boolean`、`object`、`array` 和 `any`。末尾的 `?` 表示该参数为可选参数。

`ctx` 包含 `session_id`、`block_id`、`client_id`、`origin` 和 `server`。Rex 未知的字段则不存在。`run` 返回的值即为该操作的结果。

在 `run` 中抛出的错误会使操作失败，错误消息即为抛出的内容。抛出的表会以其 `message` 字段作为错误消息，因此 `error({ code = "no_plan", message = "no plan named demo" })` 会以 `no plan named demo` 失败。没有 `message` 字符串的表会以 `(error object is a table value)` 失败。`pcall` 仍会返回该表本身。

### `rex.invoke(name[, args])`

运行一个操作并返回其结果，或返回 `nil` 和错误消息。当操作抛出的是表时，错误消息取该表的 `message` 字段，与 [`rex.action`](#rexaction) 相同。

在配置文件中，只能调用该文件自身定义的操作。在脚本中，脚本未定义的名称由服务端运行，因此脚本可以调用配置文件中定义的操作。

调用最多可嵌套 16 层。

### `rex.client.queue(name[, args])`

请求客户端执行其自身的操作之一，例如 `pane.zoom`。

在操作中，排队的操作会在 `run` 返回后按顺序运行，若 `run` 失败则被丢弃。在脚本中，每个操作都会立即执行。

当没有客户端可请求时，会引发错误。

## 自定义 UI

参见[自定义 UI](../customize/custom-ui.md)。

### `rex.ui.input{ ... }`

在命令面板中请用户输入一行文本，并返回用户输入的内容。没有回答时返回 `nil`、一个原因和详细信息。

```lua
local name, why = rex.ui.input{ title = "New branch" }
```

| 选项 | 说明 |
| --- | --- |
| `title` | 必需。问题的标题。 |
| `placeholder` | 输入框为空时显示的提示文本。 |
| `value` | 输入框的初始文本，供用户编辑。 |
| `confirm` | 提交行的标签。 |
| `timeout` | 等待回答的秒数。默认为 300，上限为 3600。 |

原因为 `cancelled`、`timeout`、`no_client`、`unsupported`、`busy` 或 `failed`。`detail` 在 `failed` 时为一句说明，其他原因为 `nil`。参见[无回答时的返回值](../customize/custom-ui.md#无回答时的返回值)。

提示只在操作的 `run` 及其直接调用的函数中有效。在其他任何位置调用，都会返回 `nil` 和 `failed`。在通过 `rex do` 运行的脚本中，它始终返回 `nil` 和 `unsupported`。

### `rex.ui.pick{ ... }`

在命令面板中显示列表，并返回用户所选列表项的 `id`。它接受与 `rex.ui.input` 相同的选项，以及以下选项：

```lua
local fruit = rex.ui.pick{
  title = "Pick a fruit",
  items = { "Apple", "Banana", "Cherry" },
}
```

| 选项 | 说明 |
| --- | --- |
| `items` | 必需。供选择的列表，最多 2,000 项。 |
| `multiple` | 设为 `true` 时，用户可以选多项，结果为 `id` 列表。 |
| `allow_other` | 设为 `true` 时，用户可以用输入的文本作答，结果为表 `{ text = "..." }`。 |

每个列表项是一个表，或一个同时作为其 `id` 和 `title` 的字符串：

| 字段 | 说明 |
| --- | --- |
| `id` | 必需。`rex.ui.pick` 为该列表项返回的值。在列表内唯一。 |
| `title` | 列表项的主要文本。默认为 `id`。 |
| `subtitle` | 第二行较弱化的副标题文本。 |
| `icon` | [图标名称](../customize/custom-ui.md#图标)之一。 |
| `detail` | 行末的短文本。 |
| `selected` | 设为 `true` 时该项默认处于勾选状态。仅在启用 `multiple` 时有效。 |

## 调用 Rex

参见 [Lua 脚本](../automate/lua-scripts.md#调用-rex)。

本节中的每个调用均返回一个结果表，或在失败时返回 `nil` 和错误消息。除非条目另有说明，调用失败绝不会引发错误。

### `rex.session.<method>(args)`

调用会话方法。`args` 是一个表。若省略 `session_id`，则会自动填充。其他 ID（如 `block_id`）不会自动填充。

```lua
local view, err = rex.session.view{}
```

| 方法 | 说明 |
| --- | --- |
| `view` | 返回会话的窗口、布局和块。 |
| `list_blocks` | 列出每个块及其处于已放置还是已分离状态。 |
| `list_clients` | 列出连接到该会话的客户端。 |
| `describe_block` | 返回块的放置位置及其提供的方法。 |
| `new_window` | 从布局创建窗口。 |
| `new_split` | 在现有块旁边创建分屏。 |
| `new_block` | 创建块而不将其放置在布局中。 |
| `new_layer` | 在窗口中创建浮动层。 |
| `close_window` | 关闭窗口及其内部的所有块。 |
| `close_layer` | 关闭浮动层及其内部的所有块。 |
| `move_block` | 将块移动到另一个块旁的新分屏中。 |
| `swap_blocks` | 交换两个块的位置。 |
| `detach_block` | 从布局中移除块但不关闭它。 |
| `float_block` | 将平铺块移动到新的浮动层中。 |
| `zoom_block` | 切换或设置块是否填满其所在窗口。 |
| `resize_pane` | 移动两个块之间的边框。 |
| `resize_layer` | 设置浮动层的位置和大小。 |
| `set_layer_state` | 最小化浮动层或将其恢复为正常状态。 |
| `raise_layer`, `lower_layer` | 更改浮动层的叠放顺序。 |
| `move_window` | 在标签页顺序中移动窗口。 |
| `focus_block` | 聚焦某个块。 |
| `focus_window` | 聚焦某个窗口。 |
| `focus_direction` | 聚焦指定方向上最近的块。 |
| `focus_next_pane`, `focus_previous_pane` | 聚焦下一个或上一个窗格。 |
| `focus_next_window`, `focus_previous_window` | 聚焦下一个或上一个窗口。 |
| `set_label` | 设置会话的标签。 |
| `set_window_label` | 设置窗口的标签。 |
| `set_block_label` | 设置块的标签。 |
| `own_block`, `disown_block` | 为发起调用的客户端认领块，或放弃块。 |
| `attach`, `detach` | 更改脚本接收事件的目标会话。仅在通过 `rex do` 运行的脚本中生效。 |
| `help` | 描述会话中可用的方法。 |

如需了解方法的参数与结果，请附带完整方法名称运行 `rex api describe`：

```sh
rex api describe session.new_split
```

其他名称也会发往服务端。因此，较旧版本 `rex do` 运行的脚本仍可调用只有较新服务端才提供的方法。服务端没有该名称时，会引发错误，并建议你可能想用的名称：

```lua
rex.session.new_spilt{ direction = "horizontal" }
-- session.new_spilt: no such method. Did you mean new_split?
```

如需尝试只有部分服务端提供的方法，请用 `pcall` 调用。当服务端没有上表中的方法时，该方法仍返回 `nil` 和错误消息。

`rex.session` 上的每个名称都是函数，因此 `if rex.session.foo then` 始终为真。它无法判断服务端是否有 `foo`。

### `rex.client.<method>(args)`

调用客户端方法，例如 `perform` 或 `inspect`。省略 `client_id` 时，会从 `ctx.client_id` 填充。

```lua
rex.client.perform{
  action = "client.scroll.lines",
  args   = { count = -5 },
}
```

调用始终发往运行该 Lua 的服务端，因为客户端连接到该服务端。服务端没有该方法时，会像 `rex.session` 一样引发错误。

在没有 `ctx.client_id` 的情况下，例如 `terminal.bell` 的处理程序中，需要传入 `client_id`。否则调用返回 `nil` 和错误消息。

某些方法（例如 `set_label` 和 `undo_close`）始终作用于发送请求的客户端。在配置文件中，该客户端就是 `ctx.client_id` 中的客户端，因此以下操作会为运行它的客户端设置标签：

```lua
rex.action{
  name  = "label_studio",
  title = "Label Studio",
  run   = function(ctx, args)
    rex.client.set_label{ label = "studio" }
  end,
}
```

通过 `rex do` 运行的脚本本身就是客户端，因此即使指定 `-C`，这些方法也会在那里返回 `nil` 和错误消息。接受 `client_id` 的方法（例如 `perform`）会作用于 `-C` 指定的客户端。较旧的服务端会拒绝来自 Lua 的 `set_label` 和 `undo_close`。

`rex.client.queue` 是唯一例外。它不会发往服务端。参见 [`rex.client.queue`](#rexclientqueuename-args)。

如需了解方法的参数与结果，请用完整方法名称（例如 `client.perform`）运行 `rex api describe`。

### `rex.call(method[, args])`

按完整名称调用任何服务端方法，包括 `rex.session` 未涵盖的方法。

```lua
local result, err = rex.call("session.list")
```

`rex api list` 可打印所有方法。

`rex.call` 不会自动填充任何 ID。要向块发送输入事件（例如粘贴、按键或滚轮滚动），调用 `block.event` 并写出所有 ID：

```lua
rex.call("block.event", {
  session_id = rex.session_id,
  block_id   = rex.block_id,
  event      = { type = "paste", payload = { text = "make test" } },
})
```

事件直接发往块，因此按键绑定不会看到它。[`block.event`](api.md#blockevent) 说明了每种事件。

### `rex.block.call(creator, method[, args])`

在块上调用方法。`creator` 是块类型的完整名称。若省略 `block_id`，则从当前块自动填充。

```lua
local terminal = "com.superlogical.terminal"
local title = rex.block.call(terminal, "title", {}).title
```

终端的方法包括：

| 方法 | 说明 |
| --- | --- |
| `format` | 将屏幕内容以文本、HTML 或 VT 转义序列形式返回。 |
| `process` | 描述终端的子进程和前台进程。 |
| `pwd` | 返回终端最近报告的工作目录。 |
| `title` | 返回终端的标题。 |
| `size` | 返回终端的尺寸（以字符单元格和像素为单位）。 |
| `write` | 向终端写入字节，如同键盘输入。 |
| `input` | 一次写入文本、粘贴内容和按键。 |
| `reset` | 重置终端。 |
| `clear` | 清除屏幕和回滚缓冲区，保留当前行。 |
| `resize` | 请求调整终端尺寸。 |
| `set_theme` | 替换终端的默认颜色。 |
| `program_status` | 返回程序报告的状态记录。 |
| `program_resume_records` | 返回程序为[程序恢复](../build/program-resume.md)报告的命令。 |
| `list_dir` | 列出指定路径下的目录。 |
| `ports` | 列出终端内程序监听的 TCP 端口。 |
| `modes` | 列出终端模式以及各模式是否开启。 |
| `input_mode` | 返回终端处理键盘输入的方式，例如是否回显。 |
| `clipboard_read` | 读取程序复制到剪贴板的文本。 |
| `blob_read` | 读取过大、无法放入单个回复或事件的结果。 |
| `upload_begin` | 开始向终端所在机器上传文件。 |
| `download_begin` | 开始从终端所在机器下载文件。 |

`input` 接受一个 `parts` 列表。每项可以是 `text`、`paste` 或 `key`。它会在一次写入中发送全部内容，因此其他输入无法插入它们之间。即使程序未启用括号粘贴模式（bracketed paste），粘贴内容后接 `enter` 也会提交文本：

```lua
rex.block.call(terminal, "input", {
  parts = { { paste = "make test" }, { key = "enter" } },
})
```

指定 `area` 时，`format` 只返回终端的一部分。以下示例返回不含回滚缓冲区的活动屏幕：

```lua
local screen = rex.block.call(terminal, "format", {
  area = { from = { tag = "active", x = 0, y = 0 } },
})
```

较旧的服务端会忽略 `area` 并返回整个终端。`rex api describe com.superlogical.terminal.format` 说明了 `area` 接受的坐标。

### `rex.block([target[, creator]])`

返回一个块的句柄。对该句柄调用的方法会发往该块。

```lua
local tests = rex.block("tests")
tests:write{ data = "make test\r" }
```

省略 `target` 时，使用当前块，即 `ctx.block_id` 指定的块。没有当前块时会引发错误。

`target` 可以是块 ID，也可以是 `-b` 接受的其他值，例如标签。除完整 ID 外的值只在创建句柄时查找一次，因此即使其他块后来占用该标签，句柄仍指向原来的块。没有匹配块或匹配到多个块时，返回 `nil` 和错误消息。

`creator` 是块类型的完整名称，例如 `com.superlogical.terminal`。之后对句柄的每次调用都会失败，除非该块属于此类型。

句柄包含：

| 方法 | 说明 |
| --- | --- |
| `b:method(args)` | 调用该名称的块方法，例如 `b:program_status{}`。 |
| `b:close([args])` | 关闭块。 |
| `b:event(ev)` | 向块发送事件，例如 `{ type = "paste", text = "hi" }`。投递成功时返回 `true`。 |
| `b:call(name[, args])` | 调用块方法 `name`，即使该方法名为 `close`、`event` 或 `call`。 |
| `b.id` | 块的 ID。 |
| `b.session_id` | 持有该块的会话 ID。 |

每个方法都返回与 `rex.block.call` 相同的值。调用方法时使用冒号。使用点号调用（例如 `b.write{}`）会引发错误。

在调用参数中，凡可接收块 ID 的位置都可使用句柄，例如 `rex.session.focus_block{ block_id = b }`。当 `block_id` 是句柄且调用未指定 `session_id` 时，调用使用句柄所属的会话。句柄出现在其他字段中时，仅作为块 ID 发送。`rex.call` 不会填充任何值，因此在那里需要自行传入 `session_id`。

焦点移动时，句柄仍保留其块。因此可以将句柄保存在变量中供以后使用。`rex.server(label).block` 返回该服务端上一个块的句柄。

### `rex.layout`

用于构建 `new_window`、`new_split` 和 `new_layer` 所接受的 `layout` 表的函数。它们仅构建表结构，不调用任何内容。

| 函数 | 说明 |
| --- | --- |
| `rex.layout.block{ flavor, options }` | 单个块。`flavor` 指定要创建的类型，例如 `com.superlogical.terminal.shell`。 |
| `rex.layout.horizontal(ratio, a, b)` | 水平分割的两个布局。`ratio` 为分配给 `a` 的比例（0 到 1 之间）。 |
| `rex.layout.vertical(ratio, a, b)` | 垂直分割的两个布局。 |

终端的选项包括：

| 选项 | 说明 |
| --- | --- |
| `command` | 包含要运行的程序及其参数的列表。若省略，则启动交互式 Shell。 |
| `shell` | 要使用的 Shell。`none` 则直接启动 `command`。 |
| `cwd` | 工作目录。 |
| `initial_input` | 终端启动后自动输入的文本。 |
| `exit` | `{ on_completion = false }` 在程序退出后仍保持终端开启。 |

## 事件

参见 [Lua 事件](../automate/lua-events.md)。这些函数仅在通过 `rex do` 运行的脚本中生效。

### `rex.on(event, fn)`

每当发生 `event` 时调用 `fn(ctx, ev)`。`ev` 保存事件的各个字段。`ctx` 是操作的 `run` 函数所接收的同一个表，其中 `ctx.origin` 设置为 `event`。对于块事件，会设置 `ctx.block_id`；对于客户端引起的事件（例如 `client_connected`），会设置 `ctx.client_id`。

[事件参考](events.md)列出了事件名称。

### `rex.wait(event[, filter][, timeout])`

阻塞直到发生 `event`，并返回 `ev` 和 `ctx`。若先达到 `timeout` 秒，则返回 `nil` 和 `"timeout"`。

`filter` 是事件必须匹配的字段表，或是以 `filter(ev, ctx)` 形式调用并在匹配时返回 `true` 的函数。

表中的字段可以是块句柄，它会匹配该块的 ID。因此 `{ block_id = pane }` 与 `{ block_id = pane.id }` 等效。函数中必须与 `pane.id` 比较，因为 Lua 不会将句柄视为与字符串相等。

### `rex.sleep(seconds)`

阻塞指定的秒数，支持小数。

### `rex.stop([code])`

立即结束脚本。`rex do` 退出并返回状态码 `code`，默认为 0。

## 主机与其他服务端

### `rex.host{ ... }`

声明所连接的另一个 Rex 服务端。仅在配置文件中有效。

| 字段 | 说明 |
| --- | --- |
| `label` | 必需。主机的名称。 |
| `endpoints` | 必需。地址列表，按顺序尝试连接。 |
| `endpoint` | 单个地址，可替代 `endpoints`。 |
| `id` | 稳定 ID，使主机在重命名时仍能保持其身份标识。 |
| `icon` | 供客户端显示的图标名称。 |

### `rex.servers()`

以列表形式返回正在运行的操作或脚本可用的其他服务端的标签。

### `rex.server(label)`

返回一个包含与 `rex` 相同的 `session`、`block` 和 `call` 函数的表，其调用发往该服务端。对未知标签会引发错误。

通过其进行的调用不会自动填充 `session_id` 或 `block_id`。

## 设置

参见[设置](../customize/config.md#设置)和[恢复规则](../customize/resume-rules.md)。

### `rex.set(key, value)`

将点分名称的设置项 `key` 设为 `value`。

```lua
rex.set("resume.trust.claude.dir", "~/code")
```

`value` 可以是布尔值、数字、字符串或由它们组成的表。对于保存命名条目的设置（例如 `resume.trust`），传入 `false` 会移除该条目。

错误的值会报错，未知的键会发出警告。两者都会在调用所在行报告，且文件的其余部分仍会继续加载。在脚本中，每次调用都会接受检查，但不会产生实际效果。

### `rex.match.uuid`

匹配 UUID 的匹配器。目前仅适用于[恢复规则](../customize/resume-rules.md#添加规则)。

```lua
rex.match.uuid { prefix = "T-" }
```

也可以传入选项表来调用该匹配器。不传任何选项调用（即 `rex.match.uuid()`）与 `rex.match.uuid` 等效。

| 选项 | 说明 |
| --- | --- |
| `prefix` | 紧邻 UUID 之前、位于同一参数中的固定文本，例如 `T-015d3962-6f9e-45c3-92bc-c7cef5068215` 中的 `T-`。必须完全匹配（区分大小写）。 |

如果传入未知选项，或 `prefix` 不是字符串，则使用该匹配器的规则会被跳过，并发出警告。

### `rex.match.id`

匹配标识符的匹配器（定义为 1 到 128 个字母、数字和下划线）。目前仅适用于[恢复规则](../customize/resume-rules.md#添加规则)。

它接受与 [`rex.match.uuid`](#rexmatchuuid) 相同的选项，例如 `rex.match.id { prefix = "ses_" }`。

### `rex.match.name`

匹配名称的匹配器，例如 `my-proj`、`1234.tty.host` 或 `deploy/web`。名称由 1 到 255 个字母、数字以及 `_ . - @ : /` 组成，必须以字母、数字或 `_` 开头，且绝不能包含 `/.`。目前仅适用于[恢复规则](../customize/resume-rules.md#添加规则)。

名称绝不能是标志、绝对路径，或类似 `./x`、`../x` 的路径。若要匹配文件，请使用会检查文件所在位置的 [`rex.match.under(dir)`](#rexmatchunderdir)。

它接受与 [`rex.match.uuid`](#rexmatchuuid) 相同的选项。

### `rex.match.any`

匹配任意一个非空且不以 `-` 开头的参数的匹配器。仅适用于带有 `detect = true` 的恢复规则。参见[识别程序](../customize/resume-rules.md#识别程序)。

如果未设置 `detect` 的规则使用了它，该规则会被跳过并发出警告，因为会上报状态的程序可能会在其位置放入任意内容。

### `rex.match.under(dir)`

匹配位于 `dir` 内部的绝对路径（不包括 `dir` 本身）的匹配器。`dir` 必须为绝对路径或以 `~` 开头。目前仅适用于[恢复规则](../customize/resume-rules.md#添加规则)。

在带有 `detect = true` 的规则中，当相对路径与程序工作目录拼接后位于 `dir` 内部时，它也会匹配该相对路径。

## 其他函数

用于运行命令、定时器、JSON 和日志记录的函数。参见[运行命令](../automate/lua-scripts.md#运行命令)与[定时器](../automate/lua-scripts.md#定时器)。

### `rex.exec(argv[, opts])`

运行命令，等待其退出，并返回结果表。仅在命令完全未运行时（例如程序不存在时）返回 `nil` 和错误消息。

```lua
local r, err = rex.exec({ "git", "status", "--short" }, { cwd = dir })
```

`argv` 是由字符串组成的列表：首先是程序名，随后是其各项参数。没有 Shell 会对其进行解析，因此参数无需加引号。名称中不含斜杠的程序会在命令的 `PATH` 中查找。

`opts` 是一个可选表：

| 选项 | 说明 |
| --- | --- |
| `cwd` | 工作目录。默认为 Rex 自身的工作目录。 |
| `env` | 要设置的环境变量，例如 `{ GIT_DIR = "/repo/.git" }`。设为 `false` 可移除对应变量。 |
| `clear_env` | 设为 `true` 时从空环境启动。`env` 中的设置依然有效。 |
| `stdin` | 写入命令标准输入的字符串。 |
| `timeout` | 超时秒数，超时后向命令发送 `SIGTERM`，两秒后再发送 `SIGKILL`。 |
| `stdout`, `stderr` | 设为 `false` 时丢弃该流。默认均捕获。 |
| `text` | 设为 `false` 时在 Windows 上保留输出中的 `\r\n`。 |

Rex 未知的选项会被忽略并输出警告。

结果包含以下内容：

| 字段 | 说明 |
| --- | --- |
| `code` | 退出状态码；若因信号终止则为 `-1`。 |
| `signal` | 该信号的名称（例如 `SIGTERM`），若无信号则为 `nil`。 |
| `stdout`, `stderr` | 命令打印的内容。未输出任何内容时为 `""`。 |
| `timed_out` | 若因 `timeout` 终止命令则为 `true`。 |
| `ok` | 当 `code` 为 0 且命令未超时时为 `true`。 |

非零退出状态码依然属于有效结果，而非错误。请检查 `ok` 字段。

命令在定义它的文件所在的同一台机器上运行。Rex for Mac 中的操作会在 Mac 上启动命令，即使其会话位于远程主机。

当配置文件中的操作等待命令执行时，服务端会继续处理按键和其他操作。而在其他所有场景下，该等待均会阻塞脚本。

### `rex.exec.start(argv[, opts])`

启动命令并在不等待其退出的情况下返回句柄，或返回 `nil` 和错误消息。它接受与 `rex.exec` 相同的参数，并额外支持以下选项：

| 选项 | 说明 |
| --- | --- |
| `stdin` | 设为 `true` 时保持标准输入开启以供 `h:write` 使用。 |
| `stdout`, `stderr` | 每当有输出到达时调用的函数。单次回调的内容可能在行中截断。 |
| `detach` | 设为 `true` 时允许命令在其启动者的生命周期结束后继续运行。 |

句柄包含以下方法和字段：

| 方法 | 说明 |
| --- | --- |
| `h:wait([seconds])` | 等待命令退出并返回与 `rex.exec` 相同的结果结构。若先达到 `seconds` 秒则返回 `nil` 和 `"timeout"`。 |
| `h:write(data)` | 写入标准输入。成功返回 `true`，失败返回 `nil` 和错误消息。 |
| `h:close_stdin()` | 关闭标准输入。 |
| `h:kill([signal])` | 发送信号，默认为 `SIGTERM`。`signal` 可以是名称（如 `SIGINT`）或数字。 |
| `h:running()` | 返回命令是否仍在运行。 |
| `h.pid` | 命令的进程 ID。 |

命令的存续周期与其启动者的工作周期相同。当操作、处理程序或定时器返回，或者脚本顶层执行结束时，Rex 会停止其启动的命令。使用 `detach = true` 启动的命令绝不会以此方式被停止。

### `rex.exec.session(argv[, opts])`

在会话所在主机上运行命令，等待其退出，并返回结果表。仅在命令从未运行时返回 `nil` 和错误消息，例如没有可运行命令的会话时。

```lua
local r, err = rex.exec.session(
  { "git", "branch", "--show-current" }, { block = ctx.block_id })
```

Rex 会在会话中创建一个终端，并在命令退出后关闭它。该终端不会放入任何窗口。命令在会话所在机器上运行，即使该机器是远程主机；它会在你的 Shell 设置的同一 `PATH` 中查找程序。Shell 启动文件或提示钩子输出的内容（例如当日消息）不会包含在 `output` 中。

`opts` 是一个可选表：

| 选项 | 说明 |
| --- | --- |
| `cwd` | 工作目录。默认为你的主目录。 |
| `block` | 终端，例如 `ctx.block_id`。命令在该终端中运行的程序的工作目录启动。同时设置两者时，以 `cwd` 为准。 |
| `env` | 要设置的环境变量，与 `rex.exec` 相同。设为 `false` 可移除对应变量。它们优先于 Shell 的启动文件。 |
| `interactive` | 设为 `true` 时，还会读取 Shell 的交互式启动文件（例如 `~/.zshrc`），并运行其提示钩子。 |
| `timeout` | 等待命令退出的秒数。默认为 10。 |
| `max_bytes` | 最多返回的输出字节数。 |

结果包含以下内容：

| 字段 | 说明 |
| --- | --- |
| `code` | 退出状态码；若因信号或超时结束命令则为 `-1`。 |
| `output` | 命令打印的内容，与终端显示一致，但不含颜色。 |
| `timed_out` | 若因 `timeout` 终止命令则为 `true`。 |
| `truncated` | 若 `output` 在 `max_bytes` 处截断则为 `true`。 |
| `ok` | 当 `code` 为 0 且命令未超时时为 `true`。 |

命令看到的是终端，而不是管道。除非 `env` 另行设置，Rex 会将 `PAGER` 和 `GIT_PAGER` 设为 `cat`，因此 `git log` 不会等待分页器。在终端中按列打印内容的程序仍会如此，因此要用 `ls -1` 让每行只显示一个名称。`output` 仅包含终端回滚缓冲区中的内容，因此输出过大时会丢失开头。

本地服务端上的调用约需 70 ms。对于远程主机上的会话，它发出的少量 API 调用各自增加一次往返耗时。等待方式与 `rex.exec` 相同。

### `rex.after(seconds, fn)`

在 `seconds` 秒后调用 `fn(ctx)` 一次，并返回一个具有与 [`rex.every`](#rexeveryseconds-fn) 相同方法的定时器。`seconds` 可以为零或小数。

`ctx` 是操作的 `run` 函数所接收的相同表，其中 `ctx.origin` 设置为 `timer`。API 调用默认针对脚本的会话和块。

### `rex.every(seconds, fn)`

每隔 `seconds` 秒调用 `fn(ctx)` 一次，直到定时器被取消，并返回一个定时器。`seconds` 必须大于零。

若定时器周期到达时脚本仍处于忙碌状态，`fn` 会在脚本空闲时运行一次，在此期间错过的周期将被丢弃。

定时器具有两个方法：

| 方法 | 说明 |
| --- | --- |
| `t:cancel()` | 停止定时器。 |
| `t:active()` | 返回 `true` 直到定时器被取消或完成最后一次触发。 |

`fn` 中的错误会被报告，定时器将继续运行。一个脚本最多可同时拥有 1,024 个定时器。若再创建一个，脚本将以状态码 1 终止。

### `rex.json.encode(value[, opts])`

将 Lua 值转换为 JSON 文本，或返回 `nil` 和错误消息。`opts.indent = true` 会将文本缩进两个空格。

```lua
local text = rex.json.encode({ name = "work", panes = { 1, 2 } })
```

表的转换方式与在 API 调用中相同。键为 1 到 n 的表转换为数组，其他任何表（包括空表）均转换为对象。函数或包含自身的循环引用表无法编码。

### `rex.json.decode(text)`

将 JSON 文本转换为 Lua 值，或返回 `nil` 和错误消息。`null` 变为 `nil`，数组中的 `null` 将被丢弃。

### `rex.log([level, ]message)`

写入日志消息。`level` 为 `debug`、`info`、`warn` 或 `error`，默认为 `info`。在脚本中，该消息会直接输出到终端。

在配置文件中，日志行会写入[服务端日志](../customize/config.md#日志)，调用它的代码行作为 `source`：

```lua
rex.log("hello from init")
```

```
INFO  hello from init command="rex server run" component=config source=init.lua:1
```

传入两个或更多参数时，仅当第一个参数恰好是上述四个级别之一时才会被当作 `level`。其他任何值都属于消息内容，级别为 `info`，因此 `rex.log("deploy", id)` 会用制表符连接并记录 `deploy` 和 `id`。

在配置文件中，服务端先允许突发写入 200 行，之后每秒 20 行，超出的部分会被丢弃并输出一条 `dropped N lines` 警告。每行最多 4 KiB，超长行以 `… (N more bytes)` 结尾。换行符会写成 `\n`，因此一次调用就是一行。`rex.log` 绝不会让按键等待。

## 脚本值

仅在通过 `rex do` 运行的脚本中可用。

| 变量 | 说明 |
| --- | --- |
| `rex.args` | 脚本的参数（作为表）。未传递参数时为空表。 |
| `rex.session_id` | 脚本所针对运行的会话 ID。 |
| `rex.block_id` | 脚本所针对运行的块 ID，若无则为 `nil`。 |
| `rex.client_id` | 通过 [`-C`](../automate/cli.md#命令目标) 或 `REX_CLIENT` 指定的客户端 ID，或为 `nil`。 |
