> 原文：https://www.superlogical.com/rex/docs/reference/windows-settings
> 原文版本：8fd486e0722b（抓取于 2027-01-01）

# Windows 设置

本页列出 Rex for Windows 中的所有设置项及其所在位置。

<div class="reference-page settings" hidden></div>

## 服务端

### Rex 服务端（Rex Server）

位于“设置”>“服务端”>“Rex Server”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-rex-server-install-rex-server-as-a-system-service" data-entry="Install Rex Server as a System Service"></span>Install Rex Server as a System Service（将 Rex Server 安装为系统服务） | 需要管理员权限。<span hidden>In Settings &gt; Server &gt; Rex Server.</span> |

### Tailscale

位于“设置”>“服务端”>“Tailscale”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-tailscale-serve-over-tailscale" data-entry="Serve over Tailscale"></span>Serve over Tailscale（通过 Tailscale 提供服务） | 通过你的 tailnet 连接到本地 Rex 服务端。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> |
| <span id="setting-tailscale-limit-access-to-your-tailscale-account" data-entry="Limit access to your Tailscale account"></span>Limit access to your Tailscale account（限制仅你的 Tailscale 账户可访问） | Rex 会验证调用方是否登录了你的 Tailscale 账户。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> |
| <span id="setting-tailscale-preferred-hostname" data-entry="Preferred Hostname"></span>Preferred Hostname（偏好主机名） | 用于生成 Tailscale 地址。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> |
| <span id="setting-tailscale-tailscale-tags" data-entry="Tailscale Tags"></span>Tailscale Tags（Tailscale 标签） | 可选。以带标签设备身份运行，由 tailnet 策略决定谁可以连接。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>tag, acl, policy, tagged, device</span> |
| <span id="setting-tailscale-tailscale-control-server" data-entry="Tailscale Control Server"></span>Tailscale Control Server（Tailscale 控制服务器） | 可选。自托管控制服务器的 URL。留空则使用 Tailscale。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>headscale, login, server, url, self-hosted, coordination</span> |

### 服务端版本（Server Version）

位于“设置”>“服务端”>“Server Version”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-server-version-server-channel" data-entry="Server Channel"></span>Server Channel（服务端通道） | Bundled：随 Rex 附带的服务端。Snapshot：Bleeding Edge，每次改动都会生成新构建，可能不稳定。Preview：面向测试者的带标签构建。Stable：面向所有人的正式发布，目前尚不可用。需要开启开发者模式。<span hidden>In Settings &gt; Server &gt; Server Version.</span> |
| <span id="setting-server-version-executable-path" data-entry="Executable Path"></span>Executable Path（可执行文件路径） | Rex 为本地服务端和 SSH 主机运行的 `rex` 可执行文件路径，例如 `C:\Users\you\Applications\Rex\rex.exe`。留空则使用随 Rex 附带的服务端。当策略仅允许从特定文件夹运行程序时使用。<span hidden>In Settings &gt; Server &gt; Server Version.</span> <span hidden>rex.exe, executable, binary, path, server, ssh, policy, applocker, gpo</span> |

## 常规

### 安装（Installation）

位于“设置”>“常规”>“Installation”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-installation-start-rex-at-login" data-entry="Start Rex at Login"></span>Start Rex at Login（登录时启动 Rex） | <span hidden>In Settings &gt; General &gt; Installation.</span> |

### 更新（Updates）

位于“设置”>“常规”>“Updates”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-updates-update-channel" data-entry="Update Channel"></span>Update Channel（更新通道） | Stable：面向所有人的正式发布，目前尚不可用。Preview：面向测试者的带标签构建。Snapshot：Bleeding Edge，包含每个通过 CI 的提交，可能不稳定。需要开启开发者模式。<span hidden>In Settings &gt; General &gt; Updates.</span> |
| <span id="setting-updates-check-for-updates" data-entry="Check for updates"></span>Check for updates（检查更新） | Rex 在后台检查更新的频率。选择 Automatic 时每天检查一次，在 Snapshot 通道上每小时检查一次。选择 Manually 时，仅在你主动触发时检查。<span hidden>In Settings &gt; General &gt; Updates.</span> <span hidden>how often, frequency, interval, schedule, hourly, daily, weekly, hour, day, week, automatically, manually, never, off, disable, stop</span> |
| <span id="setting-updates-download-new-updates-when-available" data-entry="Download New Updates When Available"></span>Download New Updates When Available（有新更新时自动下载） | 在后台下载更新，并提示是否安装。<span hidden>In Settings &gt; General &gt; Updates.</span> |
| <span id="setting-updates-automatically-install-updates" data-entry="Automatically Install Updates"></span>Automatically Install Updates（自动安装更新） | 发现更新后立即安装，在 Rex 重启后生效。<span hidden>In Settings &gt; General &gt; Updates.</span> |

### 应用（App）

位于“设置”>“常规”>“App”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-app-app-icon" data-entry="App Icon"></span>App Icon（应用图标） | Rex 在任务栏、Alt+Tab、开始菜单和桌面快捷方式上显示的图标。<span hidden>In Settings &gt; General &gt; App.</span> <span hidden>icon, taskbar, alt+tab, titlebar, rexie, vibe, shell, spookie, alternate</span> |
| <span id="setting-app-show-tray-icon" data-entry="Show Tray Icon"></span>Show Tray Icon（显示托盘图标） | 服务端运行时在通知区域显示 Rex 图标。<span hidden>In Settings &gt; General &gt; App.</span> <span hidden>notification area, system tray, taskbar, menu bar</span> |
| <span id="setting-app-restore-window-position" data-entry="Restore Window Position"></span>Restore Window Position（恢复窗口位置） | 重新打开时，将窗口恢复到上次关闭时的位置和大小。<span hidden>In Settings &gt; General &gt; App.</span> <span hidden>remember, size, placement, position, location, startup, launch</span> |
| <span id="setting-app-minimize-to-tray-on-quit" data-entry="Minimize to Tray on Quit"></span>Minimize to Tray on Quit（关闭时最小化到托盘） | 关闭最后一个窗口后，保持 Rex 在系统托盘中运行。<span hidden>In Settings &gt; General &gt; App.</span> <span hidden>notification area, system tray, close, last window</span> |

### 客户端信息（Client Info）

位于“设置”>“常规”>“Client Info”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-client-info-label" data-entry="Label"></span>Label（标签） | 为这台电脑命名，以便在客户端列表中显示并从 `rex` 命令指定目标。<span hidden>In Settings &gt; General &gt; Client Info.</span> |
| <span id="setting-client-info-remote-control" data-entry="Remote Control"></span>Remote Control（远程控制） | 允许 Rex 和其他客户端在此应用中执行操作。<span hidden>In Settings &gt; General &gt; Client Info.</span> |

## 远程主机

### SSH

位于“设置”>“远程主机”>“SSH”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-ssh-ssh-agent" data-entry="SSH agent"></span>SSH agent（SSH agent） | `ssh` 为 `ssh://` 主机查找密钥的位置：Windows agent，或自定义 agent 的 socket。<span hidden>In Settings &gt; Remote Hosts &gt; SSH.</span> <span hidden>ssh-agent, keys, identity, socket, pipe, 1password, bitwarden, pageant, keepassxc</span> |
| <span id="setting-ssh-ssh-agent-socket" data-entry="SSH agent socket"></span>SSH agent socket（SSH agent socket） | 自定义 agent 的 socket 或命名管道路径，例如 `\\.\pipe\openssh-ssh-agent`。当 SSH agent 设为 Custom 时使用。<span hidden>In Settings &gt; Remote Hosts &gt; SSH.</span> <span hidden>ssh-agent, SSH_AUTH_SOCK, pipe, socket</span> |

## 界面

### 快速终端（Quick Terminal）

位于“设置”>“界面”>“Quick Terminal”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-quick-terminal-shortcut" data-entry="Shortcut"></span>Shortcut（快捷键） | 在任何应用中显示或隐藏快速终端的快捷键。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> |
| <span id="setting-quick-terminal-host" data-entry="Host"></span>Host（主机） | 在本机或远程主机上打开快速终端会话。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, host, server, remote, this computer, session, where</span> |
| <span id="setting-quick-terminal-open-on" data-entry="Open on"></span>Open on（打开位置） | 在鼠标所在显示器、活动窗口所在显示器或主显示器上打开快速终端。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, display, screen, monitor, mouse, pointer, cursor, active window, front window, multiple displays, primary display, main display</span> |
| <span id="setting-quick-terminal-pin-to" data-entry="Pin to"></span>Pin to（固定到边缘） | 将快速终端贴靠在顶部、左侧、右侧或底部边缘打开。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, pin, position, edge, side, top, bottom, left, right, quake, anchor, place</span> |
| <span id="setting-quick-terminal-width" data-entry="Width"></span>Width（宽度） | 设置固定边缘的快速终端占显示器宽度的百分比。设为 0 使用该边缘的默认值。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, width, size, wide, percent</span> |
| <span id="setting-quick-terminal-height" data-entry="Height"></span>Height（高度） | 设置固定边缘的快速终端占显示器高度的百分比。设为 0 使用该边缘的默认值。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, height, size, tall, percent</span> |
| <span id="setting-quick-terminal-toolbar" data-entry="Toolbar"></span>Toolbar（工具栏） | 始终显示快速终端的工具栏、悬停时显示或隐藏。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, toolbar, tab bar, window controls, always show, on hover, hidden, chrome</span> |
| <span id="setting-quick-terminal-close-when-focus-is-lost" data-entry="Close when focus is lost"></span>Close when focus is lost（失去焦点时关闭） | 点击其他窗口时隐藏快速终端，或使其保持置顶。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, focus, lose focus, click away, autohide, auto hide, hide, close, always on top, pin, stay on top, float</span> |
| <span id="setting-quick-terminal-hide-during-screen-sharing" data-entry="Hide during screen sharing"></span>Hide during screen sharing（屏幕共享时隐藏） | 在屏幕共享、录屏和截图中隐藏快速终端。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal, screen sharing, share, recording, screenshot, capture, privacy, hide</span> |

### 窗口（Window）

位于“设置”>“界面”>“Window”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-window-titlebar-mode" data-entry="Titlebar Mode"></span>Titlebar Mode（标题栏模式） | Default 将标签页放入标题栏。Expanded 在标签页上方为标题栏单独留一行。Compact 使用更矮的标签栏。<span hidden>In Settings &gt; Interface &gt; Window.</span> |
| <span id="setting-window-show-window-controls" data-entry="Show Window Controls"></span>Show Window Controls（显示窗口控制按钮） | 在标题栏中显示最小化、最大化和关闭按钮。隐藏时，使用 Alt+F4 或任务栏关闭或最小化窗口。<span hidden>In Settings &gt; Interface &gt; Window.</span> <span hidden>minimize, maximize, restore, close, buttons, caption, titlebar, hide</span> |
| <span id="setting-window-ui-scale-factor" data-entry="UI Scale Factor"></span>UI Scale Factor（界面缩放比例） | 缩放界面，包括界面文字和终端文字。<span hidden>In Settings &gt; Interface &gt; Window.</span> |
| <span id="setting-window-ui-font-family" data-entry="UI Font Family"></span>UI Font Family（界面字体） | 用于标签页、菜单和对话框的字体。<span hidden>In Settings &gt; Interface &gt; Window.</span> |
| <span id="setting-window-ui-font-weight" data-entry="UI Font Weight"></span>UI Font Weight（界面字重） | 界面字体的粗细。400 为常规。<span hidden>In Settings &gt; Interface &gt; Window.</span> |
| <span id="setting-window-sidebar-text-size" data-entry="Sidebar Text Size"></span>Sidebar Text Size（侧边栏文字大小） | 设置侧边栏中主机、会话和标签页标题的文字大小。<span hidden>In Settings &gt; Interface &gt; Window.</span> <span hidden>sidebar, text, font, size, tab, session, host, title, larger, bigger</span> |
| <span id="setting-window-boomer-mode" data-entry="Boomer Mode"></span>Boomer Mode（经典滚动条模式） | 使用更宽且两端带箭头按钮的滚动条。<span hidden>In Settings &gt; Interface &gt; Window.</span> <span hidden>scrollbar, scroll bar, arrows, buttons, bigger, wider, classic, accessibility</span> |

### 标签页（Tabs）

位于“设置”>“界面”>“Tabs”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-tabs-tab-placement" data-entry="Tab Placement"></span>Tab Placement（标签页位置） | 将标签页显示在终端上方、左侧或右侧边栏，或终端下方。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> |
| <span id="setting-tabs-toolbar-behavior" data-entry="Toolbar Behavior"></span>Toolbar Behavior（工具栏行为） | 始终显示工具栏、在鼠标移至窗口对应边缘时才显示，或保持隐藏直到触发“显示工具栏”。仅在标签页位于终端上方或下方时生效。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>always show, on hover, hidden, never, reveal toolbar, auto-hide, autohide, hide tab bar, floating, titlebar, window controls, distraction free, minimal, full height, chrome</span> |
| <span id="setting-tabs-hide-tab-bar-when-there-s-only-one-tab" data-entry="Hide tab bar when there's only one tab"></span>Hide tab bar when there's only one tab（仅有一个标签页时隐藏标签栏） | 窗口只有一个标签页时收起标签栏。仅在标签页位于终端上方或下方时生效。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>single, lone, tab bar, titlebar, header, collapse, auto hide</span> |
| <span id="setting-tabs-show-tab-close-on-hover" data-entry="Show Tab Close On Hover"></span>Show Tab Close On Hover（悬停时显示标签页关闭按钮） | 仅在鼠标悬停时显示非活动标签页的关闭按钮。关闭后，侧边栏中的标签页仅在当前标签页上显示关闭按钮。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> |
| <span id="setting-tabs-closing-last-tab" data-entry="Closing last tab"></span>Closing last tab（关闭最后一个标签页时） | 关闭会话的最后一个标签页或其中的程序退出时的行为。保留的会话会以无标签页状态保持打开，直到你新建标签页。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>when the last tab closes, close last tab, final tab, empty session, keep session open, keep session, close session, destroy session, end session, exit, ctrl-d, shell exits, program exits, no tabs</span> |
| <span id="setting-tabs-tabs-fill-available-space" data-entry="Tabs fill available space"></span>Tabs fill available space（标签页填满可用空间） | 适用于水平标签页：等宽扩展标签页以填满标签栏。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>fill available space, tab width, stretch, expand, full width, equal width, maximum, capped</span> |
| <span id="setting-tabs-show-tab-icons" data-entry="Show tab icons"></span>Show tab icons（显示标签页图标） | 每个标签页显示的窗格图标数量。设为 0 则隐藏。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>icon, count, stack, panes</span> |
| <span id="setting-tabs-use-color-for-tab-icons" data-entry="Use color for tab icons"></span>Use color for tab icons（为标签页图标使用彩色） | 选择哪些标签页图标保留颜色，其余以单色绘制。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>icon, monochrome, grayscale, color, colour</span> |
| <span id="setting-tabs-shell-icon-theme" data-entry="Shell icon theme"></span>Shell icon theme（Shell 图标主题） | Shell 图标的配色。Use theme 使用终端配色绘制，Use theme accent 使用强调色绘制。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>icon, shell, terminal, color, colour, accent</span> |
| <span id="setting-tabs-keep-go-to-tab-in-the-current-session" data-entry="Keep Go to Tab in the current session"></span>Keep Go to Tab in the current session（将“前往标签页”限制在当前会话） | Go to Tab、Go to Last Tab、Next Tab 和 Previous Tab 仅计算当前会话的标签页。关闭后，侧边栏中的标签页会跨所有会话计数。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>number, numbers, shortcut, ctrl, shift, select tab, last tab, scope, session, sidebar</span> |
| <span id="setting-tabs-show-tab-shortcuts-while-holding-modifiers" data-entry="Show tab shortcuts while holding modifiers"></span>Show tab shortcuts while holding modifiers（按住修饰键时显示标签页快捷键） | 单独按住 Go to Tab 的修饰键（默认为 Ctrl+Shift），以显示每个标签页的快捷键。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>number, numbers, hint, keycap, shortcut, ctrl, shift, go to tab, select tab</span> |
| <span id="setting-tabs-tab-shortcut-delay" data-entry="Tab shortcut delay"></span>Tab shortcut delay（标签页快捷键提示延迟） | 显示标签页快捷键前需要按住修饰键的时长（毫秒）。<span hidden>In Settings &gt; Interface &gt; Tabs.</span> <span hidden>number, numbers, hint, keycap, shortcut, delay, wait, hold, ms, milliseconds</span> |

### 窗格（Panes）

位于“设置”>“界面”>“Panes”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-panes-inactive-pane-dim-amount" data-entry="Inactive Pane Dim Amount"></span>Inactive Pane Dim Amount（非活动窗格变暗程度） | 未聚焦窗格的变暗程度。<span hidden>In Settings &gt; Interface &gt; Panes.</span> |
| <span id="setting-panes-pane-style" data-entry="Pane Style"></span>Pane Style（窗格样式） | Comfortable 为窗格添加圆角和间距。Compact 让窗格紧贴边缘排列。<span hidden>In Settings &gt; Interface &gt; Panes.</span> |
| <span id="setting-panes-pane-headers" data-entry="Pane Headers"></span>Pane Headers（窗格标题栏） | Always 始终在每个窗格上方显示带标题和按钮的标题栏。Show on Hover 在鼠标悬停于对应位置时，在终端上方浮现标题和按钮。Hidden 两者都不显示。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>header, title, controls, buttons, split, float, maximize, close, show, hide, hover, never</span> |
| <span id="setting-panes-padding-x" data-entry="Padding X"></span>Padding X（水平内边距） | 设置终端文字左右两侧的留白。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>pane, padding, horizontal, x, left, right, side, inset, margin, gutter, terminal</span> |
| <span id="setting-panes-padding-y" data-entry="Padding Y"></span>Padding Y（垂直内边距） | 设置终端文字下方的留白，以及隐藏窗格标题栏时上方的留白。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>pane, padding, vertical, y, top, bottom, inset, margin, terminal</span> |
| <span id="setting-panes-fill-with-program-colors" data-entry="Fill with program colors"></span>Fill with program colors（用程序颜色填充内边距） | 将背景颜色延伸至内边距区域。Automatic 会跳过侧边孤立的彩色单元格，且仅当边缘行两端共享同一种占大部分区域的颜色时才填充上下内边距。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>padding, color, colour, extend, background, editor, helix, vim, window-padding-color</span> |
| <span id="setting-panes-include-pane-header" data-entry="Include pane header"></span>Include pane header（包含窗格标题栏） | 将背景颜色延伸至窗格标题栏。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>tint, header, program, background, color, colour</span> |
| <span id="setting-panes-autobalance-splits" data-entry="Autobalance Splits"></span>Autobalance Splits（自动均衡拆分） | 在打开或关闭窗格时均分标签页中的窗格空间。手动拖动过的分隔线保持不变。<span hidden>In Settings &gt; Interface &gt; Panes.</span> |
| <span id="setting-panes-focus-follows-mouse" data-entry="Focus Follows Mouse"></span>Focus Follows Mouse（焦点跟随鼠标） | 鼠标移动到窗格上时自动聚焦该窗格，无需点击。<span hidden>In Settings &gt; Interface &gt; Panes.</span> |
| <span id="setting-panes-floating-taskbar-corner" data-entry="Floating Taskbar Corner"></span>Floating Taskbar Corner（浮动任务栏角落） | 最小化的浮动窗口排布的角落。拖动其中一个即可将它们移到其他角落。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>minimized, minimised, floating, windows, corner, anchor, dock, taskbar, capsules</span> |

### 活动窗格（Active Pane）

位于“设置”>“界面”>“Active Pane”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-active-pane-highlight-active-pane-edges" data-entry="Highlight Active Pane Edges"></span>Highlight Active Pane Edges（高亮活动窗格边缘） | 高亮获得焦点窗格的边缘。高亮会随焦点在窗格间移动。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>border, outline</span> |
| <span id="setting-active-pane-highlight-color" data-entry="Highlight Color"></span>Highlight Color（高亮颜色） | 使用强调色、终端调色板颜色或终端文字颜色绘制高亮。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>active, pane, border, outline</span> |
| <span id="setting-active-pane-highlight-opacity" data-entry="Highlight Opacity"></span>Highlight Opacity（高亮不透明度） | 设置高亮的显示强度。非活动窗口会进一步调暗该高亮。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>active, pane, border, outline, transparency, strength</span> |
| <span id="setting-active-pane-animate-active-pane-highlight" data-entry="Animate Active Pane Highlight"></span>Animate Active Pane Highlight（活动窗格高亮动画） | Fade 将高亮淡入淡出切换到新聚焦的窗格。Move 将其平滑滑动过去。Off 立即移动。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>border, outline</span> |

### 关闭（Closing）

位于“设置”>“界面”>“Closing”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-closing-confirm-before-closing" data-entry="Confirm before closing"></span>Confirm before closing（关闭前确认） | Never 直接关闭标签页、窗格和窗口且不询问。Automatic 仅在其中运行 vim 或 ssh 等程序时询问。Always 每次都会询问。<span hidden>In Settings &gt; Interface &gt; Closing.</span> <span hidden>ask before closing, close confirmation, confirm close, confirmation, warn before closing, warning, prompt, are you sure, running program, busy, close tab, close pane, close window, never, automatic, always</span> |
| <span id="setting-closing-undo-close-time-limit" data-entry="Undo Close time limit"></span>Undo Close time limit（撤销关闭时限） | 窗格或标签页无法再恢复前的保留时长。已关闭的程序会在时限到期前继续运行，以便“撤销关闭”能将其恢复。设为 Off 会立即结束程序。<span hidden>In Settings &gt; Interface &gt; Closing.</span> <span hidden>undo, close, reopen, restore, closed, pane, tab, session, seconds, minutes, duration, off</span> |

### 菜单与提示（Menus and Toasts）

位于“设置”>“界面”>“Menus and Toasts”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-menus-and-toasts-use-native-context-menus" data-entry="Use Native Context Menus"></span>Use Native Context Menus（使用原生右键菜单） | 使用系统右键菜单代替 Rex 自带菜单。<span hidden>In Settings &gt; Interface &gt; Menus and Toasts.</span> |
| <span id="setting-menus-and-toasts-show-copy-paste-toasts" data-entry="Show Copy Paste Toasts"></span>Show Copy Paste Toasts（显示复制粘贴提示） | 在终端中复制或粘贴文本时显示提示。<span hidden>In Settings &gt; Interface &gt; Menus and Toasts.</span> |
| <span id="setting-menus-and-toasts-show-key-sequence-hints" data-entry="Show key sequence hints"></span>Show key sequence hints（显示按键序列提示） | 按下按键序列（如 `Ctrl+B C`）的第一个键后，显示后续可用的按键。关闭后按键序列仍可使用，按键模式也仍会显示其按键。<span hidden>In Settings &gt; Interface &gt; Menus and Toasts.</span> <span hidden>keyboard, chord, prefix, leader, which-key, shortcut, keybind</span> |
| <span id="setting-menus-and-toasts-open-menu-with-alt" data-entry="Open menu with Alt"></span>Open menu with Alt（使用 Alt 打开菜单） | 单独按下并松开 Alt 键时打开主菜单。如果切换输入法或使用 Alt 输入时误触菜单，可关闭此项。<span hidden>In Settings &gt; Interface &gt; Menus and Toasts.</span> <span hidden>alt, menu, menu bar, keyboard, ime, input method, japanese, focus</span> |

### 键盘（Keyboard）

位于“设置”>“界面”>“Keyboard”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-keyboard-vim-motions-in-list-search-fields" data-entry="Vim motions in list search fields"></span>Vim motions in list search fields（在列表搜索框中启用 Vim 移动） | 在命令面板和选择器中用 Ctrl+J 和 Ctrl+K 移动高亮项。关闭时，Ctrl+K 删除至行尾。<span hidden>In Settings &gt; Interface &gt; Keyboard.</span> <span hidden>vim, ctrl+j, ctrl+k, ctrl-j, ctrl-k, control j, control k, kill line, delete to end of line, emacs, list navigation, move highlight, command palette, session picker, font picker, search field</span> |

### 动画（Animation）

位于“设置”>“界面”>“Animation”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-animation-disable-animations" data-entry="Disable Animations"></span>Disable Animations（禁用动画） | 关闭所有动画。<span hidden>In Settings &gt; Interface &gt; Animation.</span> |
| <span id="setting-animation-animation-speed-multiplier" data-entry="Animation Speed Multiplier"></span>Animation Speed Multiplier（动画速度倍率） | 调整动画播放速度。<span hidden>In Settings &gt; Interface &gt; Animation.</span> |
| <span id="setting-animation-show-cursor-trail-in-inputs" data-entry="Show cursor trail in inputs"></span>Show cursor trail in inputs（在输入框中显示光标拖尾） | 文本输入框中的光标移动时显示拖尾动画。<span hidden>In Settings &gt; Interface &gt; Animation.</span> |

### 渲染（Rendering）

位于“设置”>“界面”>“Rendering”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-rendering-preferred-gpu-driver" data-entry="Preferred GPU Driver"></span>Preferred GPU Driver（首选 GPU 驱动） | Rex 在 Windows 上的渲染方式。<span hidden>In Settings &gt; Interface &gt; Rendering.</span> |
| <span id="setting-rendering-enable-vsync" data-entry="Enable VSync"></span>Enable VSync（启用垂直同步） | 将帧率同步至显示器刷新率。<span hidden>In Settings &gt; Interface &gt; Rendering.</span> |
| <span id="setting-rendering-max-fps" data-entry="Max FPS"></span>Max FPS（最大帧率） | Rex 每秒绘制的最大帧数，至少为 30。设为 0 表示匹配显示器刷新率。<span hidden>In Settings &gt; Interface &gt; Rendering.</span> <span hidden>fps, frame rate, refresh rate, hz, cpu, battery, power</span> |

### 声音（Sounds）

位于“设置”>“界面”>“Sounds”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-sounds-disable-all-sounds" data-entry="Disable All Sounds"></span>Disable All Sounds（禁用所有声音） | 关闭所有声音。<span hidden>In Settings &gt; Interface &gt; Sounds.</span> |
| <span id="setting-sounds-sound-volume" data-entry="Sound Volume"></span>Sound Volume（音量） | 所有声音的音量。<span hidden>In Settings &gt; Interface &gt; Sounds.</span> |

## 主题

### 外观（Appearance）

位于“设置”>“主题”>“Appearance”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-appearance-theme" data-entry="Theme"></span>Theme（主题） | 跟随系统浅色或深色模式，或强制使用其中一种。<span hidden>In Settings &gt; Themes &gt; Appearance.</span> |
| <span id="setting-appearance-interface-style" data-entry="Interface Style"></span>Interface Style（界面样式） | Glass 添加柔和渐变与高光，并模糊设置、菜单和命令面板背后的内容。Classic 保持扁平实色。<span hidden>In Settings &gt; Themes &gt; Appearance.</span> <span hidden>glass, classic, gradient, flat, material, shadow, highlight, rim, solid, blur, frosted, translucent, opaque</span> |
| <span id="setting-appearance-pane-material" data-entry="Pane Material"></span>Pane Material（窗格材质） | 在 Glass 界面样式下选择常规窗格或玻璃窗格；玻璃窗格的边缘会采样邻近内容。<span hidden>In Settings &gt; Themes &gt; Appearance.</span> <span hidden>pane glass, glass panes, regular panes, standard panes, plain panes, pane rim, sampled rim, edge light, glint, specular highlight, border</span> |
| <span id="setting-appearance-tint-with-theme" data-entry="Tint With Theme"></span>Tint With Theme（随主题着色） | 将调色板应用于整个应用，而不仅仅是终端。<span hidden>In Settings &gt; Themes &gt; Appearance.</span> |

### 外观效果（Appearance Effects）

位于“设置”>“主题”>“Appearance Effects”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-appearance-effects-specular-highlights" data-entry="Specular Highlights"></span>Specular Highlights（镜面高光） | Glass 界面样式下标签页、窗格和按钮边缘的环境光。关闭此项可降低 GPU 占用。<span hidden>In Settings &gt; Themes &gt; Appearance Effects.</span> <span hidden>specular, highlights, rim, rims, edge light, edge lighting, edge glow, glow, glass edges, ambient light, reflections, gpu</span> |
| <span id="setting-appearance-effects-reflect-highlighted-edges" data-entry="Reflect Highlighted Edges"></span>Reflect Highlighted Edges（反射高亮边缘） | 镜面高光会反射附近活动窗格高亮的光线。需要启用玻璃窗格和“高亮活动窗格边缘”。<span hidden>In Settings &gt; Themes &gt; Appearance Effects.</span> <span hidden>reflect, reflection, highlighted edges, rim, edge lighting, glow, active pane border, focus border, tint, light</span> |

### 颜色（Colors）

位于“设置”>“主题”>“Colors”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-colors-use-system-accent-color" data-entry="Use System Accent Color"></span>Use System Accent Color（使用系统强调色） | 将 Windows 强调色用于界面强调色和终端选区。<span hidden>In Settings &gt; Themes &gt; Colors.</span> |
| <span id="setting-colors-accent-color-dark-mode" data-entry="Accent Color (Dark Mode)"></span>Accent Color (Dark Mode)（强调色（深色模式）） | 覆盖深色模式下调色板的强调色。<span hidden>In Settings &gt; Themes &gt; Colors.</span> |
| <span id="setting-colors-accent-color-light-mode" data-entry="Accent Color (Light Mode)"></span>Accent Color (Light Mode)（强调色（浅色模式）） | 覆盖浅色模式下调色板的强调色。<span hidden>In Settings &gt; Themes &gt; Colors.</span> |
| <span id="setting-colors-adaptive-color-palette" data-entry="Adaptive Color Palette"></span>Adaptive Color Palette（自适应调色板） | 调整调色板颜色以提升可读性。<span hidden>In Settings &gt; Themes &gt; Colors.</span> |

### 窗口背景（Window Background）

位于“设置”>“主题”>“Window Background”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-window-background-use-transparent-background" data-entry="Use Transparent Background"></span>Use Transparent Background（使用透明背景） | 使窗口背景呈半透明。<span hidden>In Settings &gt; Themes &gt; Window Background.</span> |
| <span id="setting-window-background-background-opacity" data-entry="Background Opacity"></span>Background Opacity（背景不透明度） | 开启“随主题着色”时，主题颜色覆盖透明背景的程度。0 完全显示背景材质，1 完全遮盖。<span hidden>In Settings &gt; Themes &gt; Window Background.</span> <span hidden>window, window background opacity, opacity, transparency, alpha, translucent, see-through, background-opacity, mica, acrylic, strength</span> |
| <span id="setting-window-background-window-backdrop" data-entry="Window Backdrop"></span>Window Backdrop（窗口背景材质） | 透过透明背景显示的内容。Mica 会用桌面壁纸着色，Acrylic 会模糊后方的窗口。<span hidden>In Settings &gt; Themes &gt; Window Background.</span> <span hidden>mica, acrylic, blur, glass, frosted, translucent, transparency, material</span> |

### 深色模式（Dark Mode）

位于“设置”>“主题”>“Dark Mode”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-dark-mode-dark-theme-color-palette" data-entry="Dark Theme Color Palette"></span>Dark Theme Color Palette（深色主题调色板） | 深色模式下终端使用的调色板。<span hidden>In Settings &gt; Themes &gt; Dark Mode.</span> |
| <span id="setting-dark-mode-use-extended-dark-theme-palette" data-entry="Use Extended Dark Theme Palette"></span>Use Extended Dark Theme Palette（使用扩展深色主题调色板） | 使用深色主题的 16–255 号颜色，而非 xterm 标准调色板。<span hidden>In Settings &gt; Themes &gt; Dark Mode.</span> <span hidden>extended palette, extended colors, extended colours, 16, 255, 256 colors, xterm, standard palette, color cube, colour cube, grayscale ramp, greyscale ramp, generated palette, palette-generate, compatibility, dark mode</span> |

### 浅色模式（Light Mode）

位于“设置”>“主题”>“Light Mode”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-light-mode-light-theme-color-palette" data-entry="Light Theme Color Palette"></span>Light Theme Color Palette（浅色主题调色板） | 浅色模式下终端使用的调色板。<span hidden>In Settings &gt; Themes &gt; Light Mode.</span> |
| <span id="setting-light-mode-use-extended-light-theme-palette" data-entry="Use Extended Light Theme Palette"></span>Use Extended Light Theme Palette（使用扩展浅色主题调色板） | 使用浅色主题的 16–255 号颜色，而非 xterm 标准调色板。<span hidden>In Settings &gt; Themes &gt; Light Mode.</span> <span hidden>extended palette, extended colors, extended colours, 16, 255, 256 colors, xterm, standard palette, color cube, colour cube, grayscale ramp, greyscale ramp, generated palette, palette-generate, compatibility, light mode</span> |

## 终端

### 排版（Typography）

位于“设置”>“终端”>“Typography”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-typography-terminal-font-family" data-entry="Terminal font family"></span>Terminal font family（终端字体） | 终端使用的字体。未安装时回退到默认字体。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> |
| <span id="setting-typography-show-all-fonts" data-entry="Show all fonts"></span>Show all fonts（显示所有字体） | 在终端字体列表中列出所有已安装字体，而不仅限于等宽字体。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> |
| <span id="setting-typography-font-style" data-entry="Font style"></span>Font style（字形样式） | 选择终端字体已安装的字形，例如 Light 或 Book。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>face, variant, italic, oblique, regular, light, medium, semibold, book, condensed, width</span> |
| <span id="setting-typography-font-size" data-entry="Font size"></span>Font size（字号） | 终端字体大小（单位：磅）。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> |
| <span id="setting-typography-font-weight" data-entry="Font weight"></span>Font weight（字重） | 终端字体的粗细。400 为常规。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> |
| <span id="setting-typography-line-height" data-entry="Line height"></span>Line height（行高） | 增加或减少终端行距。1 为字体的自然行高。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>cell height, line spacing, leading, adjust-cell-height, spacing, taller, compact, multiplier</span> |
| <span id="setting-typography-render-bold-and-italic" data-entry="Render bold and italic"></span>Render bold and italic（渲染粗体和斜体） | 绘制粗体和斜体文本、仅绘制其中一种，或两者都不绘制。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>font-style-bold, font-style-italic, disable bold, no bold, disable italic, no italic, upright, regular, bold, italic</span> |
| <span id="setting-typography-force-bold-and-italic-styles" data-entry="Force bold and italic styles"></span>Force bold and italic styles（强制粗体和斜体样式） | 对没有原生样式的字体使用伪粗体和伪斜体渲染。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>font-synthetic-style, synthetic, synthesize, pseudo bold, fake bold, faux bold, fake italic, faux italic, oblique, missing bold, missing italic, pixel font</span> |

### 颜色（Colors）

位于“设置”>“终端”>“Colors”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-colors-force-theme-palette-for-text" data-entry="Force theme palette for text"></span>Force theme palette for text（强制文本使用主题调色板） | 将文本颜色映射到最接近的主题颜色。<span hidden>In Settings &gt; Terminal &gt; Colors.</span> <span hidden>force theme colors, force theme colours, remap, match colors, palette, ansi, rgb, truecolor, true color, 256 colors, extended colors, replace, consistent</span> |
| <span id="setting-colors-bold-text-uses-bright-colors" data-entry="Bold text uses bright colors"></span>Bold text uses bright colors（粗体文本使用亮色） | 始终以主题的亮 ANSI 颜色绘制粗体文本，或仅在浅色或深色主题下启用。<span hidden>In Settings &gt; Terminal &gt; Colors.</span> <span hidden>use bright colors for bold text, bold, bright, bold is bright, bold-is-bright, bold-color, colour, ansi, emphasis, highlight, ghostty, light, dark, appearance</span> |

### 光标（Cursor）

位于“设置”>“终端”>“Cursor”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-cursor-cursor-style" data-entry="Cursor style"></span>Cursor style（光标样式） | 终端光标的形状。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>shape, beam, caret, bar, block, underline</span> |
| <span id="setting-cursor-force-style" data-entry="Force style"></span>Force style（强制样式） | 忽略程序修改光标形状的请求。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>override, application, ignore, shape</span> |
| <span id="setting-cursor-blink-cursor" data-entry="Blink cursor"></span>Blink cursor（光标闪烁） | 使终端光标闪烁。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> |
| <span id="setting-cursor-blink-speed" data-entry="Blink speed"></span>Blink speed（闪烁速度） | 光标闪烁的速度。System 跟随系统设置，Custom 使用“闪烁间隔”。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>flashing, steady, slow, fast, normal, system, custom</span> |
| <span id="setting-cursor-blink-interval" data-entry="Blink interval"></span>Blink interval（闪烁间隔） | 当“闪烁速度”设为 Custom 时，光标闪烁的间隔时间（毫秒）。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>speed, duration, frequency, ms, milliseconds, custom</span> |
| <span id="setting-cursor-adjust-thickness" data-entry="Adjust thickness"></span>Adjust thickness（调整粗细） | 设置光标描边宽度（0.5 至 3 像素）：竖线和下划线的宽度，以及方块的边框。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>cursor thickness, width, weight, stroke, thick, thin, bold, pixels, px, adjust-cursor-thickness, outline, border, hollow, inactive, unfocused</span> |
| <span id="setting-cursor-rounded-corners" data-entry="Rounded corners"></span>Rounded corners（圆角光标） | 将光标边角设为圆角。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>round, rounded cursor, corner radius, capsule, pill, soft, insertion point, square</span> |
| <span id="setting-cursor-hide-mouse-while-typing" data-entry="Hide mouse while typing"></span>Hide mouse while typing（输入时隐藏鼠标） | 在终端中输入时隐藏鼠标指针，移动鼠标后重新显示。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> |

### 光标着色器（Cursor Shader）

位于“设置”>“终端”>“Cursor Shader”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-cursor-shader-cursor-shader" data-entry="Cursor shader"></span>Cursor shader（光标着色器） | 终端光标移动时显示的效果。<span hidden>In Settings &gt; Terminal &gt; Cursor Shader.</span> |

### 滚动（Scrolling）

位于“设置”>“终端”>“Scrolling”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-scrolling-smooth-scrolling" data-entry="Smooth scrolling"></span>Smooth scrolling（平滑滚动） | 为终端滚动添加动画效果。<span hidden>In Settings &gt; Terminal &gt; Scrolling.</span> |
| <span id="setting-scrolling-scroll-speed-multiplier" data-entry="Scroll speed multiplier"></span>Scroll speed multiplier（滚动速度倍率） | 鼠标滚轮和触控板滚动终端的距离。设为 1 跟随系统每格滚动行数的设置。<span hidden>In Settings &gt; Terminal &gt; Scrolling.</span> <span hidden>wheel, mouse, trackpad, touchpad, sensitivity, fast, slow, mouse-scroll-multiplier</span> |
| <span id="setting-scrolling-scroll-with-wheel-click" data-entry="Scroll with wheel click"></span>Scroll with wheel click（滚轮点击滚动） | 按住鼠标滚轮并移动鼠标以滚动。关闭后会将滚轮点击发送给终端中运行的程序。<span hidden>In Settings &gt; Terminal &gt; Scrolling.</span> <span hidden>middle, click, button, autoscroll, auto-scroll, pan, drag, mouse</span> |
| <span id="setting-scrolling-ctrl-scroll-changes-font-size" data-entry="Ctrl+scroll changes font size"></span>Ctrl+scroll changes font size（Ctrl+滚轮调整字号） | 按住 Ctrl 并滚动鼠标滚轮以放大或缩小字体。<span hidden>In Settings &gt; Terminal &gt; Scrolling.</span> <span hidden>zoom, wheel, mouse, font, size, bigger, smaller</span> |

### 选择（Selection）

位于“设置”>“终端”>“Selection”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-selection-copy-on-selection" data-entry="Copy on selection"></span>Copy on selection（选中即复制） | 选中文本时自动复制到剪贴板。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> |
| <span id="setting-selection-play-animation-on-copy" data-entry="Play animation on copy"></span>Play animation on copy（复制时播放动画） | 复制文本时闪烁选区。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> |
| <span id="setting-selection-paste-on-right-click" data-entry="Paste on right click"></span>Paste on right click（右键粘贴） | 右键点击时从剪贴板粘贴。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> |
| <span id="setting-selection-paste-on-middle-click" data-entry="Paste on middle click"></span>Paste on middle click（中键粘贴） | 在终端中点击鼠标滚轮时从剪贴板粘贴。开启时，“滚轮点击滚动”在终端中不可用。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>wheel, button, mouse, xterm</span> |
| <span id="setting-selection-warn-before-pasting" data-entry="Warn before pasting"></span>Warn before pasting（粘贴前警告） | 在粘贴可能执行命令的文本（例如向不支持括号粘贴的程序粘贴多行文本）前进行询问。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> |
| <span id="setting-selection-use-compose-input-on-unsafe-paste" data-entry="Use Compose Input on unsafe paste"></span>Use Compose Input on unsafe paste（不安全粘贴时使用组合输入） | 在“组合输入”中打开可能执行命令的文本，以便发送前检查和编辑。仅在开启“粘贴前警告”时生效。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>compose, composer, paste, clipboard, multiline, multiple lines, review, edit, warning</span> |
| <span id="setting-selection-trim-trailing-whitespace-when-pasting" data-entry="Trim trailing whitespace when pasting"></span>Trim trailing whitespace when pasting（粘贴时去除行尾空白） | 粘贴单行文本时去除末尾的空格和换行符。不适用于多行文本或支持括号粘贴的程序。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>newline, new line, line break, space, strip, remove, clipboard, return, enter</span> |

### 链接（Links）

位于“设置”>“终端”>“Links”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-links-links-that-open-apps" data-entry="Links that open apps"></span>Links that open apps（打开应用的链接） | 网页、邮件和文件链接会直接打开。其他链接（如 `ssh://`）会启动为其注册的应用，而终端中的任意程序都可能打印此类链接。<span hidden>In Settings &gt; Terminal &gt; Links.</span> <span hidden>custom scheme, protocol, handler, url, vscode, ssh, ask, always open, never open, trusted</span> |

### 选择颜色（Selection Colors）

位于“设置”>“终端”>“Selection Colors”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-selection-colors-selection-foreground" data-entry="Selection Foreground"></span>Selection Foreground（选区前景色） | 选择选区内的文字颜色。<span hidden>In Settings &gt; Terminal &gt; Selection Colors.</span> <span hidden>foreground, text color, colour, contrast, invert, inverse</span> |
| <span id="setting-selection-colors-selection-background" data-entry="Selection Background"></span>Selection Background（选区背景色） | 选择选区文字后方的填充颜色。<span hidden>In Settings &gt; Terminal &gt; Selection Colors.</span> <span hidden>background, highlight color, colour, fill, invert, inverse</span> |

### 上传（Uploads）

位于“设置”>“终端”>“Uploads”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-uploads-files-to-upload-at-once" data-entry="Files to upload at once"></span>Files to upload at once（同时上传的文件数） | 单次拖放中同时复制到另一台主机的文件数量。<span hidden>In Settings &gt; Terminal &gt; Uploads.</span> <span hidden>upload, uploads, drop, drag, copy, files, parallel, concurrent, simultaneous, at once, transfer</span> |

### 组合输入（Compose Input）

位于“设置”>“终端”>“Compose Input”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-compose-input-send-with" data-entry="Send with"></span>Send with（发送快捷键） | 设为 Ctrl+Enter 时，Enter 用于换行。设为 Enter 时，Shift+Enter 用于换行。<span hidden>In Settings &gt; Terminal &gt; Compose Input.</span> <span hidden>compose, composer, message, enter, return, ctrl, newline, new line, submit</span> |
| <span id="setting-compose-input-use-terminal-font" data-entry="Use terminal font"></span>Use terminal font（使用终端字体） | 使用终端的字体和字号编写，而非界面字体。<span hidden>In Settings &gt; Terminal &gt; Compose Input.</span> <span hidden>compose, composer, message, font, monospace, mono, typeface, code</span> |

### 标题（Titles）

位于“设置”>“终端”>“Titles”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-titles-prefer-generated-titles" data-entry="Prefer generated titles"></span>Prefer generated titles（优先使用自动生成的标题） | 显示正在运行的程序及其目录，而非 shell 设置的标题。程序自行设置的标题以及你为标签页指定的名称仍会显示。<span hidden>In Settings &gt; Terminal &gt; Titles.</span> <span hidden>tab title, shell title, window title, path, directory, folder, cwd</span> |

### 新建会话（New Sessions）

位于“设置”>“终端”>“New Sessions”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-new-sessions-default-folder" data-entry="Default folder"></span>Default folder（默认文件夹） | 新会话的起始文件夹。新标签页和拆分窗格会从源窗格的文件夹启动。如果该文件夹在主机（如远程主机）上不存在，则回退到该主机的主目录。<span hidden>In Settings &gt; Terminal &gt; New Sessions.</span> <span hidden>new session, working directory, cwd, folder, directory, path, start in, startup folder, default directory, projects, code, home</span> |

### 高级（Advanced）

位于“设置”>“终端”>“Advanced”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-advanced-icon-fallback-font" data-entry="Icon fallback font"></span>Icon fallback font（图标回退字体） | 主字体缺少图标（如 Nerd Font 和 Powerline 符号）时优先尝试的字体。默认使用内置的 Symbols Nerd Font。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> <span hidden>nerd font, symbols, powerline, glyphs</span> |
| <span id="setting-advanced-fallback-fonts" data-entry="Fallback fonts"></span>Fallback fonts（回退字体） | 主字体和图标字体缺少字符时按顺序尝试的字体。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> |
| <span id="setting-advanced-character-spacing" data-entry="Character spacing"></span>Character spacing（字符间距） | 收紧或拉宽终端字符间距。可使用整数像素（如 `-1`）或百分比（如 `-10%`）。0 为字体的自然间距。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> <span hidden>letter spacing, kerning, tracking, cell width, adjust-cell-width, tighter, wider, pixels, percent, font width, compress</span> |
| <span id="setting-advanced-ligatures" data-entry="Ligatures"></span>Ligatures（连字） | 将 `->` 和 `!=` 等字符合并显示为单个符号。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> <span hidden>font features, font-feature, calt, liga, arrows, operators, fira code, jetbrains mono, cascadia code</span> |
| <span id="setting-advanced-font-features" data-entry="Font features"></span>Font features（字体特性） | 终端字体的 OpenType 特性，例如 `zero`（带斜线的零）或 `ss01`。在前面加 `-` 可关闭该特性，或使用 `ss01=2` 指定取值。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> <span hidden>font-feature, opentype, slashed zero, stylistic set, character variant, zero, ss01, cv01</span> |
| <span id="setting-advanced-use-cleartype" data-entry="Use ClearType"></span>Use ClearType（使用 ClearType） | 使用 ClearType 子像素抗锯齿渲染终端文字。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> |
| <span id="setting-advanced-cleartype-gamma" data-entry="ClearType gamma"></span>ClearType gamma（ClearType 伽马值） | 调整终端和界面中文字的粗细观感。默认值为 1.8。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> <span hidden>font, smoothing, antialiasing, text, weight, thin, bold, blurry</span> |
| <span id="setting-advanced-cleartype-contrast" data-entry="ClearType contrast"></span>ClearType contrast（ClearType 对比度） | 使终端和界面中的深色文字更清晰锐利。默认值为 0.5。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> <span hidden>font, smoothing, antialiasing, text, weight, thin, bold, blurry</span> |
| <span id="setting-advanced-use-transparent-terminal-background" data-entry="Use Transparent Terminal Background"></span>Use Transparent Terminal Background（使用透明终端背景） | 使终端背景也呈半透明。当“背景不透明度”低于 0.5 时，会关闭终端文字的 ClearType。<span hidden>In Settings &gt; Terminal &gt; Advanced.</span> |

## Shell 设置（Shell）

### 启动命令（Startup Command）

位于“设置”>“Shell”>“Startup Command”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-startup-command-startup-command" data-entry="Startup command"></span>Startup command（启动命令） | 本机新标签页打开的内容：列表中的 shell ID，或可执行文件及其参数。使用引号对参数分组。留空则使用默认 shell。<span hidden>In Settings &gt; Shells &gt; Startup Command.</span> |

## 快捷键

更改应用中的键盘快捷键。位于“设置”>“快捷键”。

## 集成

### 编码智能体（Coding Agents）

位于“设置”>“集成”>“Coding Agents”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-coding-agents-integrate-with-available-agents" data-entry="Integrate with available agents"></span>Integrate with available agents（与可用智能体集成） | 为受支持的智能体安装 Rex skill 和会话 hook。<span hidden>In Settings &gt; Integrations &gt; Coding Agents.</span> |

### 智能体行为（Agent Behavior）

位于“设置”>“集成”>“Agent Behavior”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-agent-behavior-let-agents-name-sessions" data-entry="Let agents name sessions"></span>Let agents name sessions（允许智能体命名会话） | 允许智能体根据正在处理的任务命名会话。<span hidden>In Settings &gt; Integrations &gt; Agent Behavior.</span> |

## 通知

### 常规（General）

位于“设置”>“通知”>“General”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-general-notification-position" data-entry="Notification Position"></span>Notification Position（通知位置） | 选择浮动通知在窗口中的显示位置。<span hidden>In Settings &gt; Notifications &gt; General.</span> <span hidden>toast, in-app, placement, banner, location, anchor, top, bottom, left, center, right</span> |
| <span id="setting-general-terminal-bell" data-entry="Terminal Bell"></span>Terminal Bell（终端响铃） | 程序触发终端响铃时播放提示音。<span hidden>In Settings &gt; Notifications &gt; General.</span> |

### 程序状态（Program Status）

位于“设置”>“通知”>“Program Status”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-program-status-enable-status-working" data-entry="Enable status: Working"></span>Enable status: Working（启用状态：正在运行） | 在程序忙碌或报告进度时显示。关闭后会在标签页和“活动”中隐藏该状态，并停止其提示音。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, working, busy, progress, spinner, pulse, dot, hide, turn off, disable</span> |
| <span id="setting-program-status-enable-status-blocked" data-entry="Enable status: Blocked"></span>Enable status: Blocked（启用状态：等待输入/已阻塞） | 在程序需要你响应时显示。关闭后会在标签页和“活动”中隐藏该状态，并停止其提示音和通知。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, blocked, waiting, question, permission, needs attention, dot, hide, turn off, disable</span> |
| <span id="setting-program-status-enable-status-error" data-entry="Enable status: Error"></span>Enable status: Error（启用状态：错误） | 在程序报告出错时显示。关闭后会在标签页和“活动”中隐藏该状态，并停止其提示音和通知。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, error, failed, failure, dot, hide, turn off, disable</span> |
| <span id="setting-program-status-enable-status-done" data-entry="Enable status: Done"></span>Enable status: Done（启用状态：已完成） | 在程序完成任务时显示。关闭后会在标签页和“活动”中隐藏该状态，并停止其提示音和通知。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, done, finished, complete, dot, hide, turn off, disable</span> |
| <span id="setting-program-status-show-system-notifications-blocked" data-entry="Show system notifications: Blocked"></span>Show system notifications: Blocked（显示系统通知：等待输入/已阻塞） | 当 Rex 处于后台且程序需要你响应时发送通知。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, blocked, toast, banner, alert, notification center</span> |
| <span id="setting-program-status-show-system-notifications-error" data-entry="Show system notifications: Error"></span>Show system notifications: Error（显示系统通知：错误） | 当 Rex 处于后台且程序出错时发送通知。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, error, toast, banner, alert, notification center</span> |
| <span id="setting-program-status-show-system-notifications-done" data-entry="Show system notifications: Done"></span>Show system notifications: Done（显示系统通知：已完成） | 当 Rex 处于后台且程序完成时发送通知。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, done, toast, banner, alert, notification center</span> |
| <span id="setting-program-status-badge-taskbar-icon-blocked" data-entry="Badge taskbar icon: Blocked"></span>Badge taskbar icon: Blocked（在任务栏图标上显示标记：等待输入/已阻塞） | 在 Rex 的任务栏按钮上统计包含阻塞程序的标签页数量。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, blocked, badge, count, taskbar, overlay</span> |
| <span id="setting-program-status-badge-taskbar-icon-error" data-entry="Badge taskbar icon: Error"></span>Badge taskbar icon: Error（在任务栏图标上显示标记：错误） | 在 Rex 的任务栏按钮上统计包含失败程序的标签页数量。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, error, badge, count, taskbar, overlay</span> |
| <span id="setting-program-status-badge-taskbar-icon-done" data-entry="Badge taskbar icon: Done"></span>Badge taskbar icon: Done（在任务栏图标上显示标记：已完成） | 在 Rex 的任务栏按钮上统计包含已完成程序的标签页数量。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, done, badge, count, taskbar, overlay</span> |
| <span id="setting-program-status-status-change-working" data-entry="Status Change: Working"></span>Status Change: Working（状态变更音效：正在运行） | 后台标签页中的程序开始运行时播放的提示音。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> |
| <span id="setting-program-status-status-change-blocked" data-entry="Status Change: Blocked"></span>Status Change: Blocked（状态变更音效：等待输入/已阻塞） | 后台标签页中的程序需要输入时播放的提示音。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> |
| <span id="setting-program-status-status-change-error" data-entry="Status Change: Error"></span>Status Change: Error（状态变更音效：错误） | 后台标签页中的程序出错时播放的提示音。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> |
| <span id="setting-program-status-status-change-done" data-entry="Status Change: Done"></span>Status Change: Done（状态变更音效：已完成） | 后台标签页中的程序完成时播放的提示音。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> |
| <span id="setting-program-status-show-activity-in-tabs" data-entry="Show activity in tabs"></span>Show activity in tabs（在标签页中显示活动） | 当标签页中的程序正在运行、需要关注、失败或完成时在标签页上显示指示点。关闭此项也会关闭“活动”。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>program status, process status, osc 7501, agent, claude, blocked, waiting, question, permission, error, failed, status dot, status badges, notification dot, badge, working, tab status, indicator, needs attention</span> |
| <span id="setting-program-status-include-idle-processes-in-activity" data-entry="Include idle processes in activity"></span>Include idle processes in activity（在活动中包含空闲进程） | 即使查看后，仍在“活动”中保留报告为空闲状态的标签页。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>idle, idle processes, idle agents, ready, activity filter, activity popup, keep idle, show idle, include idle, always show idle processes in activity, eye</span> |
| <span id="setting-program-status-animate-blocked-tabs" data-entry="Animate blocked tabs"></span>Animate blocked tabs（为阻塞的标签页显示动画） | 使图标跳动并滚动显示消息。角标始终显示。<span hidden>In Settings &gt; Notifications &gt; Program Status.</span> <span hidden>bounce, animation, scrolling text, marquee, blocked, failed, badge</span> |

### 系统通知（System Notifications）

位于“设置”>“通知”>“System Notifications”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-system-notifications-show-system-notifications" data-entry="Show system notifications"></span>Show system notifications（显示系统通知） | 当 Rex 处于后台且程序需要你处理、失败或完成时发送通知。点击通知可打开该标签页。<span hidden>In Settings &gt; Notifications &gt; System Notifications.</span> <span hidden>toast, banner, alert, windows, notification center, agent, blocked, waiting, done, failed, background</span> |
| <span id="setting-system-notifications-badge-taskbar-icon" data-entry="Badge taskbar icon"></span>Badge taskbar icon（在任务栏图标上显示标记） | 在 Rex 的任务栏按钮上显示有多少个尚未查看且包含阻塞、失败或完成程序的标签页。<span hidden>In Settings &gt; Notifications &gt; System Notifications.</span> <span hidden>badge, count, unread, taskbar, overlay, attention, blocked, failed, done</span> |
| <span id="setting-system-notifications-terminal-notifications" data-entry="Terminal notifications"></span>Terminal notifications（终端通知） | 允许程序使用 OSC 9 或 OSC 777 发送通知。<span hidden>In Settings &gt; Notifications &gt; System Notifications.</span> <span hidden>toast, banner, alert, osc 9, osc 777, notify</span> |

## 开发者

<div class="api-tags"><span class="api-tag developer">Developer Mode</span></div>

用于开发 Rex 的选项。位于“设置”>“开发者”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-developer-developer-mode" data-entry="Developer Mode"></span>Developer Mode（开发者模式） | 在命令面板中显示开发者设置。<span hidden>In Settings &gt; Developer.</span> |
| <span id="setting-developer-enable-profiler" data-entry="Enable Profiler"></span>Enable Profiler（启用性能分析器） | 记录 Rex 绘制时的耗时。`log.txt` 中的慢帧会列出耗时最长的部分。<span hidden>In Settings &gt; Developer. Needs Developer Mode.</span> <span hidden>performance, slow, frame, timing, log</span> |
| <span id="setting-developer-editor-command" data-entry="Editor Command"></span>Editor Command（编辑器命令） | 从开发工具打开源代码的命令，例如 `subl` 或 `code -g`。`{file}` 和 `{line}` 会被替换为文件和行号，否则在末尾追加 `file:line`。留空则使用默认应用打开文件。<span hidden>In Settings &gt; Developer. Needs Developer Mode.</span> |

### 渲染（Rendering）

位于“设置”>“开发者”>“Rendering”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-rendering-cleartype-coverage-shader" data-entry="ClearType coverage shader"></span>ClearType coverage shader（ClearType 覆盖着色器） | 在着色器中混合 ClearType 文字，而不是在颜色变化时重新渲染字形。<span hidden>In Settings &gt; Developer &gt; Rendering. Needs Developer Mode.</span> |
| <span id="setting-rendering-use-tiled-rendering" data-entry="Use Tiled Rendering"></span>Use Tiled Rendering（使用分块渲染） | 仅重绘窗口中发生变化的区域。重启 Rex 后生效。<span hidden>In Settings &gt; Developer &gt; Rendering. Needs Developer Mode.</span> |
| <span id="setting-rendering-show-tiled-redraw-regions" data-entry="Show Tiled Redraw Regions"></span>Show Tiled Redraw Regions（显示分块重绘区域） | 开启分块渲染时，用红色边框标出每帧中发生变化的区域。<span hidden>In Settings &gt; Developer &gt; Rendering. Needs Developer Mode.</span> |
| <span id="setting-rendering-verify-tiled-rendering" data-entry="Verify Tiled Rendering"></span>Verify Tiled Rendering（验证分块渲染） | 开启分块渲染时，将每个局部帧与完整重绘进行对比并记录差异。速度较慢。<span hidden>In Settings &gt; Developer &gt; Rendering. Needs Developer Mode.</span> |
| <span id="setting-rendering-enable-d3d11-debug-layer" data-entry="Enable D3D11 Debug Layer"></span>Enable D3D11 Debug Layer（启用 D3D11 调试层） | 创建带调试层的 Direct3D 11 设备，将 API 误用报告至调试器输出。需要安装 Windows Graphics Tools 功能。重启 Rex 后生效。<span hidden>In Settings &gt; Developer &gt; Rendering. Needs Developer Mode.</span> |
| <span id="setting-rendering-reduce-effects-without-a-gpu" data-entry="Reduce Effects Without a GPU"></span>Reduce Effects Without a GPU（无 GPU 时减少视觉效果） | 在无 GPU 渲染时关闭背景模糊和渐变等高开销效果，并将帧率限制在最高 60 FPS。<span hidden>In Settings &gt; Developer &gt; Rendering. Needs Developer Mode.</span> <span hidden>warp, software, blur, gradient, shadow, gpu, fps, frame rate</span> |

### 实验性功能（Experimental）

位于“设置”>“开发者”>“Experimental”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-experimental-show-cursor-shader-bounds" data-entry="Show cursor shader bounds"></span>Show cursor shader bounds（显示光标着色器边界） | 用边框标出光标着色器的绘制区域。<span hidden>In Settings &gt; Developer &gt; Experimental. Needs Developer Mode.</span> |
| <span id="setting-experimental-show-menu-safe-triangles" data-entry="Show menu safe triangles"></span>Show menu safe triangles（显示菜单安全三角形） | 绘制右键菜单在鼠标移向子菜单时用于保持子菜单打开的三角形区域。<span hidden>In Settings &gt; Developer &gt; Experimental. Needs Developer Mode.</span> |
| <span id="setting-experimental-connect-through-this-server-s-tailscale" data-entry="Connect through this server’s Tailscale"></span>Connect through this server’s Tailscale（通过此服务端的 Tailscale 连接） | 无需 Tailscale 应用，即可让本机 Rex 通过此服务端访问你保存的 tailnet 主机。<span hidden>In Settings &gt; Developer &gt; Experimental. Needs Developer Mode.</span> <span hidden>tailscale, tailnet, outbound, hosts, remote</span> |

### 调优（Tuning）

位于“设置”>“开发者”>“Tuning”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-tuning-titlebar-height-override" data-entry="Titlebar Height Override"></span>Titlebar Height Override（标题栏高度覆盖） | 标题栏高度（像素），覆盖默认值。设为 0 使用默认值。<span hidden>In Settings &gt; Developer &gt; Tuning. Needs Developer Mode.</span> |
| <span id="setting-tuning-scrollbar-gutter-size" data-entry="Scrollbar Gutter Size"></span>Scrollbar Gutter Size（滚动条槽宽度） | 滚动条轨道的宽度（像素）。<span hidden>In Settings &gt; Developer &gt; Tuning. Needs Developer Mode.</span> |
| <span id="setting-tuning-scrollbar-bar-padding" data-entry="Scrollbar Bar Padding"></span>Scrollbar Bar Padding（滚动条内边距） | 滚动条与其轨道边缘之间的间距（像素）。<span hidden>In Settings &gt; Developer &gt; Tuning. Needs Developer Mode.</span> |
| <span id="setting-tuning-scrollbar-bar-radius" data-entry="Scrollbar Bar Radius"></span>Scrollbar Bar Radius（滚动条圆角半径） | 滚动条的圆角半径（像素）。<span hidden>In Settings &gt; Developer &gt; Tuning. Needs Developer Mode.</span> |
| <span id="setting-tuning-pane-spacing" data-entry="Pane Spacing"></span>Pane Spacing（窗格间距） | 窗格样式为 Comfortable 时窗格周围及彼此之间的间距。<span hidden>In Settings &gt; Developer &gt; Tuning. Needs Developer Mode.</span> |
| <span id="setting-tuning-pane-radius" data-entry="Pane Radius"></span>Pane Radius（窗格圆角半径） | 窗格样式为 Comfortable 时窗格边角的圆润程度。<span hidden>In Settings &gt; Developer &gt; Tuning. Needs Developer Mode.</span> |

### 服务端（Server）

位于“设置”>“开发者”>“Server”。

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-server-dangerously-allow-anonymous-connections" data-entry="Dangerously Allow Anonymous Connections"></span>Dangerously Allow Anonymous Connections（危险：允许匿名连接） | 同时在本机所在的所有网络上监听端口 7297，无需登录。任何能访问这台电脑的人（例如同一 Wi-Fi 下的其他人）都将获得以你的身份运行程序的完整权限。重启 Rex 服务端后生效。<span hidden>In Settings &gt; Developer &gt; Server. Needs Developer Mode.</span> |
