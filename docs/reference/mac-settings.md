> 原文：https://www.superlogical.com/rex/docs/reference/mac-settings
> 原文版本：c08cc29ba54b（抓取于 2026-12-15）

# Mac 设置

本页列出 Rex for Mac 中的所有设置项及其所在位置。任何标记为 [Bleeding Edge](mac-settings.md#setting-app-version-update-channel) 的内容均处于该更新通道中，尚未进入 Preview。

<div class="reference-page settings" hidden></div>

## 集成

### 编码智能体（Coding Agents）
向 Claude Code、Codex、OpenCode 和 Pi 讲授如何使用 Rex。位于“设置”>“集成”>“Coding Agents”。 <span hidden>agents, ai, claude, claude code, codex, opencode, pi, skill, hooks, `rex skill setup`, llm, assistant, integrations</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-coding-agents-integrate-with-available-agents" data-entry="Integrate with available agents"></span>Integrate with available agents（与可用智能体集成） | 为受支持的智能体安装 Rex skill 与会话 hook。<span hidden>In Settings &gt; Integrations &gt; Coding Agents.</span> <span hidden>install skill, remove skill, set up agents, uninstall, enable agents, disable agents, update skill</span> |

### 智能体行为（Agent Behavior）
选择 Rex 向在其终端中运行的编码智能体传递哪些信息。位于“设置”>“集成”>“Agent Behavior”。 <span hidden>agent instructions, agent rules, session hook</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-agent-behavior-let-agents-name-sessions" data-entry="Let agents name sessions"></span>Let agents name sessions（允许智能体命名会话） | 允许智能体根据其正在执行的任务标记会话名称。在开启“与可用智能体集成”时显示。<span hidden>In Settings &gt; Integrations &gt; Agent Behavior.</span> <span hidden>rename session, session label, session name, auto name, title, label sessions</span> |

## 通知

### 应用内通知（In-App Notifications）
选择浮动通知在窗口中的显示位置。位于“设置”>“通知”>“In-App Notifications”。 <span hidden>notifications, notification settings, alerts, banners, notification center, in app notifications, customize notifications</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-in-app-notifications-notification-position" data-entry="Notification position"></span>Notification position（通知位置） | 点击窗口图示中的对应位置，将通知放置在顶部或底部，并靠左、居中或靠右对齐。<span hidden>In Settings &gt; Notifications &gt; In-App Notifications.</span> <span hidden>notification position, notification placement, banner location, anchor, top left, top center, top right, bottom left, bottom center, bottom right</span> |

### 程序活动（Program Activity）
独立配置程序活动的标签页指示符、系统通知、Dock 标记和提示音。位于“设置”>“通知”>“Program Activity”。 <span hidden>program activity, tab activity, activity indicators</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-program-activity-show-activity-in-tabs" data-entry="Show activity in tabs"></span>Show activity in tabs（在标签页中显示活动） | 当标签页中的程序报告其状态时，在标签页上显示运行指示点、进度饼图以及需要关注的点和消息。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>program status, process status, osc 7501, agent, claude, progress, progress pie, blocked, waiting, question, permission, error, failed, status dot, status badges, notification dot, badge, working, tab status, indicator, needs attention</span> |
| <span id="setting-program-activity-include-idle-processes-in-activity" data-entry="Include idle processes in activity"></span>Include idle processes in activity（在活动中包含空闲进程） | 即使查看后，仍在活动过滤器和弹出窗口中保留报告为空闲状态的标签页。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>idle, idle processes, idle agents, ready, activity filter, activity popup, keep idle, show idle, include idle, always show idle processes in activity, eye</span> |
| <span id="setting-program-activity-animate-blocked-tabs" data-entry="Animate blocked tabs"></span>Animate blocked tabs（为阻塞的标签页显示动画） | 在程序处于阻塞或失败状态的标签页上使图标跳动并滚动显示消息。关闭后仅保留角标。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>bounce, bouncing, animation, animations, disable animations, scrolling text, marquee, blocked, failed, attention, distracting, badge, motion, tab icon, sidebar, activity</span> |
| <span id="setting-program-activity-show-system-notifications" data-entry="Show system notifications"></span>Show system notifications（显示系统通知） | 当 Rex 处于后台且程序报告状态时发送 macOS 系统通知，该设置独立于标签页指示符。点击通知可打开该程序的标签页。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>program notifications, agent notifications, background notifications, claude notification, notify when done, notify when blocked, notifications without tab indicators</span> |
| <span id="setting-program-activity-badge-dock-icon" data-entry="Badge Dock icon"></span>Badge Dock icon（在 Dock 图标上显示标记） | 在 Rex 的 Dock 图标上显示有多少个尚未查看且包含阻塞、失败或完成程序的标签页。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>dock badge, badge count, app icon badge, unread count, red badge, badge application icon, dock icon</span> |
| <span id="setting-program-activity-play-sounds" data-entry="Play sounds"></span>Play sounds（播放声音） | 当标签页中的程序被阻塞、报告错误或完成时播放提示音。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>sound, audio, chime, alert sound, beep, bell, audible, monoh, sound effects, program finished, done sound, mute, silence</span> |
| <span id="setting-program-activity-sound-volume" data-entry="Sound volume"></span>Sound volume（声音音量） | 设置阻塞、错误和完成提示音的播放音量，范围可低于或高于默认音量。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>volume, loudness, louder, quieter, too quiet, too loud, sound level, alert volume, notification volume, boost, gain</span> |
| <span id="setting-program-activity-working" data-entry="Working"></span>Working（正在运行） | 启用或禁用运行中程序的所有活动提醒，或单独配置其标签页指示符、通知、Dock 标记和提示音。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>working status, busy, progress, spinner, running, disable all working, enable working status</span> |
| <span id="setting-program-activity-blocked" data-entry="Blocked"></span>Blocked（等待输入/已阻塞） | 启用或禁用等待用户响应程序的所有活动提醒，或单独配置其标签页指示符、通知、Dock 标记和提示音。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>blocked status, waiting, question, permission, approval, sign in, attention sound, blocked notifications, disable all blocked, enable blocked status</span> |
| <span id="setting-program-activity-error" data-entry="Error"></span>Error（错误） | 启用或禁用报错程序的所有活动提醒，或单独配置其标签页指示符、通知、Dock 标记和提示音。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>error status, failed, failure, error sound, disable all errors, enable error status</span> |
| <span id="setting-program-activity-done" data-entry="Done"></span>Done（已完成） | 启用或禁用已完成程序的所有活动提醒，或单独配置其标签页指示符、通知、Dock 标记和提示音。<span hidden>In Settings &gt; Notifications &gt; Program Activity.</span> <span hidden>done status, finished, complete, completed, success sound, finish sound, disable all done, enable done status</span> |

### 系统通知（System Notifications）
选择终端程序是否可以发送原生 macOS 通知，并查看 Rex 针对 Tailscale 发送的通知。位于“设置”>“通知”>“System Notifications”。 <span hidden>native notifications, macOS notifications, mac notifications, tailscale alerts, terminal notifications</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-system-notifications-terminal-notifications" data-entry="Terminal notifications"></span>Terminal notifications（终端通知） | 允许程序使用 OSC 9 或 OSC 777 发送原生系统通知。<span hidden>In Settings &gt; Notifications &gt; System Notifications.</span> <span hidden>osc 9, osc 777, osc9, osc777, desktop notification, notify-send, escape sequence, program notifications, printf notify</span> |
| <span id="setting-system-notifications-tailscale-sign-in" data-entry="Tailscale sign-in"></span>Tailscale sign-in（Tailscale 登录通知） | 当 Rex 需要你登录 Tailscale 时发送原生系统通知。<span hidden>In Settings &gt; Notifications &gt; System Notifications.</span> <span hidden>tailscale login notification, sign in, authentication, account</span> |
| <span id="setting-system-notifications-tailscale-device-approval" data-entry="Tailscale device approval"></span>Tailscale device approval（Tailscale 设备批准通知） | 当 tailnet 管理员必须批准这台 Mac 时发送原生系统通知。<span hidden>In Settings &gt; Notifications &gt; System Notifications.</span> <span hidden>device approval notification, approve mac, tailnet administrator, authorization</span> |
| <span id="setting-system-notifications-tailscale-failures" data-entry="Tailscale failures"></span>Tailscale failures（Tailscale 故障通知） | 当 Tailscale 停止运行或报告错误时发送原生系统通知。<span hidden>In Settings &gt; Notifications &gt; System Notifications.</span> <span hidden>tailscale failure notification, tailscale stopped, connection error, offline</span> |

## 服务端

### Rex 服务端（Rex Server）
管理本地服务端、兼容性与诊断。位于“设置”>“服务端”>“Rex Server”。 <span hidden>start, stop, restart, status, version, api, diagnostics</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-rex-server-server-status" data-entry="Server status"></span>Server status（服务端状态） | 查看本地服务端是否正在运行以及运行了多长时间，其信息浮层中提供了版本与 API 详情。<span hidden>In Settings &gt; Server &gt; Rex Server.</span> <span hidden>health, running, stopped, preparing server, failed, error, source checkout, server details, server version, api revision, uptime, running time, how long, started, duration</span> |
| <span id="setting-rex-server-compatibility" data-entry="Compatibility"></span>Compatibility（兼容性） | 当检测到更新、兼容性问题或待应用的设置变更时，查看差异并在适当时机更新或重启服务端。<span hidden>In Settings &gt; Server &gt; Rex Server.</span> <span hidden>incompatible server, restart recommended, update `rex app`, restart server, upgrade server, newer server, available version, restart required, new features, apply settings, use bundled server, older app, backward compatible, a newer server is available, updating is optional, optional update, new API features are available, newer API features, unavailable features, server settings have changed, cannot connect to this server, this server requires a newer `rex app`, server and app are incompatible, reconnect, server compatibility, pending changes, update server, restart using included server, restart from source</span> |

### 从其他设备配对（Pair from Another Device）
查看服务进度、复制地址或配对其他设备。位于“设置”>“服务端”>“Pair from Another Device”。 <span hidden>tailnet, https, endpoint, connectivity, remote address</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-pair-from-another-device-remote-address" data-entry="Remote Address"></span>Remote Address（远程地址） | 查看服务进度与证书就绪状态，重试连接、复制地址，或使用其二维码配对设备。<span hidden>In Settings &gt; Server &gt; Pair from Another Device.</span> <span hidden>copy remote address, tailscale connection progress, https, dns, hostname, endpoint, copy, qr, scan, pair, device, iphone, ipad, certificate, waiting for certificate, tls, ssl, secure, starting, stopping, connection progress, retry, connected, disconnected, approval, error, dns recovery, set up tailscale, sign in, no address</span> |

### 已配对设备（Paired Devices）

查看已与此 Mac 配对的设备。位于“设置”>“服务端”>“Paired Devices”。 <span hidden>pairing, paired, devices, unpair, access</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-paired-devices-paired-devices" data-entry="Paired Devices"></span>Paired Devices（已配对设备） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 查看哪些已配对的设备正在使用中。<span hidden>In Settings &gt; Server &gt; Paired Devices.</span> <span hidden>paired device, remove device, unpair, revoke, pair without tailscale, pairing code</span> |

### 服务端版本（Server Version）
查看服务端版本、其是否与当前应用兼容，以及安装其他版本。位于“设置”>“服务端”>“Server Version”。 <span hidden>version, release, what's new, download</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-server-version-installed" data-entry="Installed"></span>Installed（已安装） | 查看正在运行的 Rex Server 版本，以及当前应用是否支持其全部功能。点击信息按钮可选择服务端更新通道。<span hidden>In Settings &gt; Server &gt; Server Version.</span> <span hidden>server version, running version, bundled, downloaded, works with this app, works with limits, unavailable features, release notes, changelog, server channel, bundled server, install server, download server, server release, update server, snapshot server, preview server, stable server, source checkout, source directory, checkout, repository, repo, build from source, local build, development server, installation</span> |

### Tailscale

将 Rex 连接至你的 tailnet 并控制访问权限。位于“设置”>“服务端”>“Tailscale”。 <span hidden>network, vpn, remote, secure, sharing</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-tailscale-serve-over-tailscale" data-entry="Serve over Tailscale"></span>Serve over Tailscale（通过 Tailscale 提供服务） | 启用或禁用通过 tailnet 访问 Rex。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>connect, network, vpn, share, enable, disable</span> |
| <span id="setting-tailscale-preferred-hostname" data-entry="Preferred Hostname"></span>Preferred Hostname（偏好主机名） | 选择这台 Mac 在提供服务时的 Tailscale 主机名。分配到的实际地址可能会有所不同。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>hostname, device name, dns, rename, machine, address, assigned address, host id, durable host id, identity</span> |
| <span id="setting-tailscale-limit-access-to-your-tailscale-account" data-entry="Limit access to your Tailscale account"></span>Limit access to your Tailscale account（限制仅你的 Tailscale 账户可访问） | 限制仅调用方为你自己的账户，或允许所有 tailnet 成员访问。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>security, authentication, identity, permissions, owner, members, acl</span> |
| <span id="setting-tailscale-tags" data-entry="Tags"></span>Tags（标签） | 查看此设备的 Tailscale 标签。退出登录并重新登录以更改它们。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>tag, tagged, acl tags, advertise tags, tailnet policy, machine identity, owner, access</span> |
| <span id="setting-tailscale-control-server" data-entry="Control Server"></span>Control Server（控制服务器） | 查看此设备登录所使用的控制服务器。退出登录并重新登录以更改它。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>control url, control plane, coordination server, login server, self-hosted, custom server</span> |
| <span id="setting-tailscale-sign-in-to-tailscale" data-entry="Sign in to Tailscale"></span>Sign in to Tailscale（登录至 Tailscale） | 查看账户信息与退出登录进度，配置主机名并登录，重新打开或取消注册，在未登录时关闭服务，或退出登录。<span hidden>In Settings &gt; Server &gt; Tailscale.</span> <span hidden>login, tailscale login, sign in, sign in to tailscale, log in, sign out, turn off, turn off tailscale, disable tailscale, needs login, stop asking to sign in, account, status, signed in to tailscale, enrolled account, signing in to tailscale, browser sign in, open browser, reopen browser, preparing to sign in, this may take a moment, ready to connect, awaiting connection, finish the process in your browser, taking longer than usual, slow sign in, cancel sign in, cancel login, signing out of tailscale, remove saved login, sign out progress</span> |

## 界面

### 外观（Appearance）
选择配色方案、界面材质与主题色调。位于“设置”>“界面”>“Appearance”。 <span hidden>look, visual, display, theme</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-appearance-color-scheme" data-entry="Color scheme"></span>Color scheme（配色方案） | 选择自动、浅色或深色材质的实时预览。自动模式会跟随系统外观。<span hidden>In Settings &gt; Interface &gt; Appearance.</span> <span hidden>colour, light, dark, auto, automatic, system, night mode, cards</span> |
| <span id="setting-appearance-interface-style" data-entry="Interface style"></span>Interface style（界面样式） | 预览带有当前主题色调的玻璃或经典材质，并选择表面样式。<span hidden>In Settings &gt; Interface &gt; Appearance.</span> <span hidden>glass, classic, liquid glass, material, native, system, modern, opaque, translucent, cards</span> |
| <span id="setting-appearance-tint-with-theme" data-entry="Tint with theme"></span>Tint with theme（随主题着色） | 将所选主题的颜色应用到界面各表面。<span hidden>In Settings &gt; Interface &gt; Appearance.</span> <span hidden>tint, theme colors, theme colours, palette, themed, blended, blend theme, use theme</span> |

### 高级自定义（Advanced Customization）

开启窗口透明度、模糊和非活动外观选项，或使用内置样式。从“外观”下的“高级自定义”打开。位于“设置”>“界面”>“Advanced Customization”。 <span hidden>advanced customization, customize appearance, advanced, custom</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-advanced-customization-enable-advanced-customization" data-entry="Enable advanced customization"></span>Enable advanced customization（启用高级自定义） | 应用窗口背景和非活动窗口选项，或关闭它们以使用内置样式。<span hidden>In Settings &gt; Interface &gt; Advanced Customization.</span> <span hidden>advanced, customization, customize, custom appearance, built-in styles, enable advanced customization, default styles, reset appearance, on, off</span> |

### 覆盖窗口外观（Override Window Appearance）

选择桌面透过窗口显示的程度、模糊强度、饱和度和亮度，以及窗口在非活动时是否变化。从“外观”下的“高级自定义”打开。位于“设置”>“界面”>“Override Window Appearance”。 <span hidden>window background, advanced customization, customize appearance, ghostty, desktop, inactive windows, windows, override, window appearance, gpu</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-override-window-appearance-window-transparency" data-entry="Window transparency"></span>Window transparency（窗口透明度） | 让桌面透过窗口和窗格的背景显示，同时保留它们的边缘。<span hidden>In Settings &gt; Interface &gt; Override Window Appearance.</span> <span hidden>transparency, transparent, opacity, background opacity, see through, see-through, translucent, translucency, alpha, clear, fade background, window opacity, terminal opacity, background-opacity</span> |
| <span id="setting-override-window-appearance-background-blur" data-entry="Background blur"></span>Background blur（背景模糊） | 设置窗口后方桌面的模糊强度，从清晰到系统模糊的两倍。<span hidden>In Settings &gt; Interface &gt; Override Window Appearance.</span> <span hidden>blur, blur radius, background blur, frosted, frost, sharp, vibrancy, behind window, background-blur</span> |
| <span id="setting-override-window-appearance-background-saturation" data-entry="Background saturation"></span>Background saturation（背景饱和度） | 设置窗口后方桌面的鲜艳程度，从灰色到系统饱和度的两倍，在任何模糊强度下均生效。<span hidden>In Settings &gt; Interface &gt; Override Window Appearance.</span> <span hidden>saturation, background saturation, vivid, vibrant, colorful, gray, grayscale, desaturate, muted, behind window</span> |
| <span id="setting-override-window-appearance-background-brightness" data-entry="Background brightness"></span>Background brightness（背景亮度） | 在任何模糊强度下调亮或调暗窗口后方的桌面。<span hidden>In Settings &gt; Interface &gt; Override Window Appearance.</span> <span hidden>brightness, background brightness, lighten, darken, lighter, darker, dim, behind window</span> |
| <span id="setting-override-window-appearance-use-system-appearance-when-inactive" data-entry="Use system appearance when inactive"></span>Use system appearance when inactive（非活动时使用系统外观） | 当另一个窗口或应用处于活动状态时，重新设置窗口样式，或保持其活动时的外观。<span hidden>In Settings &gt; Interface &gt; Override Window Appearance.</span> <span hidden>inactive, inactive window, inactive window styles, unfocused, not key, lose focus, focus loss, dim, flat, same look, active look, background window, system appearance, system inactive</span> |

### 外观效果（Appearance Effects）

开启或关闭窗口、标签页和窗格边缘的镜面高光。从“外观”下的“高级自定义”打开。位于“设置”>“界面”>“Appearance Effects”。 <span hidden>appearance effects, effects, advanced customization, customize appearance, edges, edge lighting</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-appearance-effects-specular-highlights" data-entry="Specular highlights"></span>Specular highlights（镜面高光） | 在标签页、窗格和窗口的边缘显示环境光，或将其关闭。<span hidden>In Settings &gt; Interface &gt; Appearance Effects.</span> <span hidden>specular, highlights, specular highlights, rim, rims, edge rim, edge light, edge lighting, edge glow, glow, glass edges, ambient light, reflections, liquid glass, turn off rims, on, off</span> |

### 工具栏（Toolbar）
选择工具栏布局，以及工具栏是始终显示还是悬停时显示。位于“设置”>“界面”>“Toolbar”。 <span hidden>workspace, chrome, layout, navigation, tab bar, title bar</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-toolbar-toolbar-layout" data-entry="Toolbar layout"></span>Toolbar layout（工具栏布局） | 将工具栏及其标签页放置在窗格上方或下方，或者窗口的左侧或右侧。<span hidden>In Settings &gt; Interface &gt; Toolbar.</span> <span hidden>toolbar layout, tab style, tab placement, tab layout, horizontal tabs, vertical tabs, vertical, horizontal, sidebar, navigation, orientation, sidebar position, above, left side, right side, bottom, below, bottom tabs, tab bar at bottom, left sidebar, right sidebar, edge, location</span> |
| <span id="setting-toolbar-toolbar-behavior" data-entry="Toolbar behavior"></span>Toolbar behavior（工具栏行为） | 始终显示工具栏、悬停时显示（隐藏标签栏或边栏标题行，直到光标移至窗口顶部），或保持隐藏直到执行“显示工具栏”。<span hidden>In Settings &gt; Interface &gt; Toolbar.</span> <span hidden>always show, on hover, show toolbar on hover, hidden, never, never show toolbar, reveal toolbar, toolbar visibility, auto-hide toolbar, autohide, hide toolbar, hide tab bar, floating toolbar, reveal, tab bar, title bar, title row, traffic lights, distraction free, minimal, full height, chrome, hot corner, hot corners</span> |

### 标签页图标（Tab icons）
选择标签页显示的窗格图标数量，以及标签页和 shell 图标的着色方式。从“工具栏”下的“自定标签页”打开。位于“设置”>“界面”>“Tab icons”。 <span hidden>workspace, icons, symbols, pane cards, icon stack, tab icons, tabs, customize tabs</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-tab-icons-use-color-for-tab-icons" data-entry="Use color for tab icons"></span>Use color for tab icons（为标签页图标使用颜色） | 选择始终、仅对活动窗格、仅对活动标签页显示彩色图标，或从不显示。<span hidden>In Settings &gt; Interface &gt; Tab icons.</span> <span hidden>colour, monochrome, grayscale, greyscale, saturation, always, never, active panes, active tabs, focused pane, selected tab</span> |
| <span id="setting-tab-icons-shell-icon-theme" data-entry="Shell icon theme"></span>Shell icon theme（Shell 图标主题） | 选择默认图形、使用主题的前景与背景色，或使用主题强调色。<span hidden>In Settings &gt; Interface &gt; Tab icons.</span> <span hidden>shell colors, shell colours, terminal icon, shell palette, default, use theme, use theme accent, accent, background, foreground, glyph</span> |
| <span id="setting-tab-icons-show-tab-icons" data-entry="Show tab icons"></span>Show tab icons（显示标签页图标） | 在垂直标签页中显示 0 到 3 个窗格图标，在水平标签页中最多显示 5 个。<span hidden>In Settings &gt; Interface &gt; Tab icons.</span> <span hidden>icon count, icons per tab, number of icons, stack size, stack limit, icon count slider, slider, maximum, none, hide icons, no icons, zero icons, one icon, two icons, three icons, four icons, five icons, 0, 1, 2, 3, 4, 5, pane icons</span> |

### 关闭标签页（Closing tabs）

选择关闭会话的最后一个标签页时，是关闭会话，还是保持会话打开但不含任何标签页。从“工具栏”下的“自定标签页”打开。位于“设置”>“界面”>“Closing tabs”。 <span hidden>tabs, close tab, customize tabs, session</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-closing-tabs-closing-last-tab" data-entry="Closing last tab"></span>Closing last tab（关闭最后一个标签页） | 选择 Close session（关闭会话），或选择 Keep session（保持会话）使会话保持打开且不含标签页。在你关闭最后一个标签页以及其程序退出时生效。<span hidden>In Settings &gt; Interface &gt; Closing tabs.</span> <span hidden>when the last tab closes, close last tab, last tab, final tab, empty session, keep session open, keep session, close session, destroy session, end session, session closes, exit, ctrl-d, control-d, shell exits, program exits, no tabs</span> |

### 标签页行为（Tab behavior）
选择水平标签页是否填满标签栏。从“工具栏”下的“自定标签页”打开。位于“设置”>“界面”>“Tab behavior”。 <span hidden>tabs, tab bar, tab sizing, customize tabs</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-tab-behavior-tabs-fill-available-space" data-entry="Tabs fill available space"></span>Tabs fill available space（标签页填满可用空间） | 适用于水平标签页：均等拉伸标签页以填满标签栏，仅在有两个或更多标签页时显示背景。<span hidden>In Settings &gt; Interface &gt; Tab behavior.</span> <span hidden>fill available space, tab width, stretch, expand, full width, equal width, maximum, capped</span> |

### 窗格（Panes）
调整窗格间距与标题栏。位于“设置”>“界面”>“Panes”。 <span hidden>workspace, chrome, layout, density, spacing, split</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-panes-pane-style" data-entry="Pane style"></span>Pane style（窗格样式） | 选择舒适（Comfortable）或紧凑（Compact）的窗格表面与间距。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>compact, comfortable, pane density, padding, gaps, spacing</span> |
| <span id="setting-panes-pane-header-behavior" data-entry="Pane header behavior"></span>Pane header behavior（窗格标题栏行为） | 控制每个窗格上方的标题与控件的显示：始终显示、悬停时显示或隐藏。<span hidden>In Settings &gt; Interface &gt; Panes.</span> <span hidden>pane headers, show pane headers, titles, toolbar, chrome, hide headers, always, always show, on hover, show on hover, hidden, never, hover, floating header, auto-hide header, pane header visibility</span> |

### 窗口（Window）
适用于边栏工具栏布局：选择边栏是否调整窗口大小、通过何种轻扫手势显示或隐藏边栏，以及边栏文字的大小。位于“设置”>“界面”>“Window”。 <span hidden>window sizing, window width, sidebar, layout, swipe, trackpad, text size</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-window-sidebar-text-size" data-entry="Sidebar text size"></span>Sidebar text size（边栏文字大小） | 在垂直标签页下可用：设置边栏中会话和标签页标题的大小，或跟随系统设置中的边栏图标大小。<span hidden>In Settings &gt; Interface &gt; Window.</span> <span hidden>sidebar text, text size, tab title size, session title size, larger text, bigger text, sidebar icon size, sidebar row size, row height, follow system size</span> |
| <span id="setting-window-preserve-width-when-resizing-sidebar" data-entry="Preserve width when resizing sidebar"></span>Preserve width when resizing sidebar（调整边栏大小时保持窗口宽度） | 在垂直标签页下可用：在显示或隐藏边栏时调整窗格大小，保持窗口总宽度不变。<span hidden>In Settings &gt; Interface &gt; Window.</span> <span hidden>keep window width, preserve window width, fixed window width, resizing sidebar, window size, resize window, shrink window, grow window, keep window size, show sidebar, hide sidebar, toggle sidebar, collapse sidebar, fold sidebar, pane width, maximized, full screen</span> |
| <span id="setting-window-use-a-gesture-to-toggle-the-sidebar" data-entry="Use a gesture to toggle the sidebar"></span>Use a gesture to toggle the sidebar（使用手势切换边栏） | 在垂直标签页下可用：选择使用单指/双指轻扫或 Option+轻扫显示/隐藏边栏，亦可关闭手势。按住 ⌥ 键可改为水平滚动内容。<span hidden>In Settings &gt; Interface &gt; Window.</span> <span hidden>show or hide sidebar, option-swipe, option swipe, ⌥, off, disable swipe, turn off swipe, no gesture, disable gesture, magic mouse, mouse, one finger, option scroll, alt scroll, option key, alt key, hold option, modifier, swipe, two finger swipe, two fingers, trackpad, gesture, trackpad gesture, sidebar swipe, swipe sidebar, fold sidebar, horizontal scroll, scroll sideways, sideways, side scroll, scroll left, scroll right, tui, diff, long lines</span> |

### 撤销关闭（Undo Close）

选择窗格或标签页在多长时间后无法恢复。位于“设置”>“界面”>“Undo Close”。 <span hidden>undo, closing</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-undo-close-time-limit" data-entry="Time limit"></span>Time limit（时间限制） | 选择窗格或标签页在多长时间后无法恢复，或关闭撤销关闭功能。<span hidden>In Settings &gt; Interface &gt; Undo Close.</span> <span hidden>undo close, reopen, restore, closed tab, closed pane, closed session, bring back, timeout, seconds, minutes, how long, close delay, keep running, accidental close, time limit</span> |

### 内边距（Padding）
设置窗格边缘与终端文本之间的间距，以及是否填充程序颜色。从“界面”›“窗格”下的“自定窗格”打开。位于“设置”>“界面”>“Padding”。 <span hidden>pane padding, terminal padding, inset, margin, margins, gutter, spacing around text, edges, window padding, pane background, background</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-padding-padding-x" data-entry="Padding X"></span>Padding X（水平内边距） | 设置终端文本左右两侧的留白间距。<span hidden>In Settings &gt; Interface &gt; Padding.</span> <span hidden>horizontal padding, x padding, left padding, right padding, side padding, horizontal inset, horizontal margin</span> |
| <span id="setting-padding-padding-y" data-entry="Padding Y"></span>Padding Y（垂直内边距） | 设置终端文本下方的留白间距，并在隐藏窗格标题栏时同时应用于上方。<span hidden>In Settings &gt; Interface &gt; Padding.</span> <span hidden>vertical padding, y padding, bottom padding, top padding, vertical inset, vertical margin</span> |
| <span id="setting-padding-fill-with-program-colors" data-entry="Fill with program colors"></span>Fill with program colors（填充程序颜色） | 允许全屏程序为内边距着色：关闭、自动或始终。<span hidden>In Settings &gt; Interface &gt; Padding.</span> <span hidden>padding color, colour, off, automatic, always, extend, extend always, background, edge cells, window-padding-color, program background, editor, full screen, tui</span> |
| <span id="setting-padding-include-pane-header" data-entry="Include pane header"></span>Include pane header（包含窗格标题栏） | 在填充内边距的同时，为窗格标题栏着色以匹配程序。<span hidden>In Settings &gt; Interface &gt; Padding.</span> <span hidden>match program backgrounds, tint, pane color, header color, pane background, terminal background, program background, editor, full screen, tui, neovim, vim, blend, match terminal</span> |

### 活动窗格（Active Pane）
高亮活动窗格的边缘。从“界面”›“窗格”下的“自定窗格”打开。位于“设置”>“界面”>“Active Pane”。 <span hidden>customize panes, customize pane behavior, pane behavior, active pane, active panes, focused pane, pane focus, focus appearance</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-active-pane-highlight-active-pane-edges" data-entry="Highlight active pane edges"></span>Highlight active pane edges（高亮活动窗格边缘） | 高亮获得焦点的窗格边缘，跟随焦点移动。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>border, outline, focus ring, active border, focused pane, highlight, highlight active pane, edge highlight, indicator, focus indicator, show border on active pane</span> |
| <span id="setting-active-pane-highlight-color" data-entry="Highlight color"></span>Highlight color（高亮颜色） | 使用强调色、终端调色板颜色或终端文本颜色绘制高亮。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>accent, accent color, theme color, terminal text, terminal foreground, foreground color, text color, highlight color, border color, focus ring color, active pane border color, swatch, color swatches, palette, red, blue, green, yellow, cyan, magenta</span> |
| <span id="setting-active-pane-highlight-opacity" data-entry="Highlight opacity"></span>Highlight opacity（高亮不透明度） | 设置高亮绘制的强度与不透明度。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>opacity, transparency, alpha, translucent, faint, subtle, strength, border opacity, border strength, focus ring opacity, highlight strength, active pane border opacity</span> |
| <span id="setting-active-pane-animate-active-pane-highlight" data-entry="Animate active pane highlight"></span>Animate active pane highlight（活动窗格高亮动画） | 淡入至新聚焦的窗格、平移至新窗格，或立即切换。<span hidden>In Settings &gt; Interface &gt; Active Pane.</span> <span hidden>fade, move, crossfade, glide, slide, animate, animation, transition, border motion, focus animation, highlight animation, border fade, border move, off, instant, no animation, active pane border animation</span> |

### 非活动窗格（Inactive Panes）

设置未聚焦窗格的绘制不透明度。从“界面”›“窗格”下的“自定窗格”打开。位于“设置”>“界面”>“Inactive Panes”。 <span hidden>inactive panes, unfocused panes, fade inactive panes, dim inactive, background panes, pane focus, focus appearance</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-inactive-panes-content-opacity" data-entry="Content opacity"></span>Content opacity（内容不透明度） | 设置未聚焦窗格内容的绘制不透明度。<span hidden>In Settings &gt; Interface &gt; Inactive Panes.</span> <span hidden>fade, fade inactive panes, fade content, dim, opacity, transparency, unfocused, focus, inactive, background pane, text, terminal, inactive pane content, fade inactive pane content, dim unfocused panes</span> |
| <span id="setting-inactive-panes-surface-opacity" data-entry="Surface opacity"></span>Surface opacity（表面不透明度） | 设置未聚焦窗格表面的绘制强度。<span hidden>In Settings &gt; Interface &gt; Inactive Panes.</span> <span hidden>fade, fade surface, dim, opacity, transparency, unfocused, focus, inactive, surface, decorations, styling, background, borders, strokes, shadows, fill, inactive pane surface, fade inactive pane surface, hide inactive pane surface, invisible, clear</span> |

### 分栏与焦点（Splits &amp; Focus）
均分标签页的分栏，并支持焦点跟随光标。从“界面”›“窗格”下的“自定窗格”打开。位于“设置”>“界面”>“Splits &amp; Focus”。 <span hidden>splits, split panes, split balancing, pointer focus, pane layout</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-splits-focus-autobalance-splits" data-entry="Autobalance splits"></span>Autobalance splits（自动均分分栏） | 在窗格打开或关闭时均等调整标签页各窗格大小，同时保留手动拖拽的分隔线位置。<span hidden>In Settings &gt; Interface &gt; Splits &amp;amp; Focus.</span> <span hidden>balance panes, equalize, even, equal size, new pane, close pane, split, resize, divider, keep divider, dragged divider, manual split size</span> |
| <span id="setting-splits-focus-focus-follows-mouse" data-entry="Focus follows mouse"></span>Focus follows mouse（焦点跟随鼠标） | 光标移至窗格上方即可聚焦该窗格，无需点击。<span hidden>In Settings &gt; Interface &gt; Splits &amp;amp; Focus.</span> <span hidden>hover, pointer, cursor, sloppy focus, mouse focus, active pane, select pane, without clicking</span> |

### 悬浮窗口（Floating Windows）
选择标签页存放最小化悬浮窗口的位置。从“界面”›“窗格”下的“自定窗格”打开。位于“设置”>“界面”>“Floating Windows”。 <span hidden>floating windows, floating panes, minimized, minimised, hidden windows, taskbar, dock</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-floating-windows-minimized-floating-windows" data-entry="Minimized floating windows"></span>Minimized floating windows（最小化悬浮窗口） | 选择标签页中最小化悬浮窗口排列的角落位置，或直接将其拖拽至该处。<span hidden>In Settings &gt; Interface &gt; Floating Windows.</span> <span hidden>corner, anchor, minimized corner, capsules, chat heads, minimize, minimise, drag, taskbar corner, move minimized windows</span> |

### 键盘与触控板（Keyboard and Trackpad）
开启或关闭列表搜索框中的 Vim 移动操作，以及用于窗格和边栏的触控板手势。位于“设置”>“界面”>“Keyboard and Trackpad”。 <span hidden>keyboard, keys, gestures, trackpad, multi-touch, fingers</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-keyboard-and-trackpad-vim-motions-in-list-search-fields" data-entry="Vim motions in list search fields"></span>Vim motions in list search fields（列表搜索框中的 Vim 移动） | ⌃J 与 ⌃K 可在命令面板和选择器中移动高亮项。关闭时，⌃K 会删除至行尾。<span hidden>In Settings &gt; Interface &gt; Keyboard and Trackpad.</span> <span hidden>vim, vim motions, control j, control k, ctrl-j, ctrl-k, ctrl+j, ctrl+k, ⌃j, ⌃k, kill line, delete to end of line, emacs, list navigation, move highlight, command palette, session picker, activity popup, font picker, search field</span> |
| <span id="setting-keyboard-and-trackpad-use-trackpad-gestures" data-entry="Use trackpad gestures"></span>Use trackpad gestures（使用触控板手势） | 在窗格上双指张开可放大窗格，捏合可恢复；轻扫可显示或隐藏边栏。<span hidden>In Settings &gt; Interface &gt; Keyboard and Trackpad.</span> <span hidden>use gestures, pinch, pinch to zoom, pinch zoom, magnify, magnification, spread, pinch zoom pane, unzoom, trackpad zoom, trackpad pinch, two finger pinch, swipe, sidebar swipe, disable gestures, turn off gestures, no gestures, trackpad gestures</span> |

### 动画（Animation）
选择窗格移动、打开和关闭的方式。位于“设置”>“界面”>“Animation”。 <span hidden>motion, animations, transitions, movement</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-animation-animation-style" data-entry="Animation style"></span>Animation style（动画样式） | 为窗格移动、活动边框以及显示/隐藏边栏选择干脆（Snappy）、自然（Natural）或关闭（Off）。开启“减弱动态效果”时为关闭。<span hidden>In Settings &gt; Interface &gt; Animation.</span> <span hidden>snappy, natural, off, spring, bounce, no bounce, overshoot, disable animations, turn off animations, reduce motion, instant, fast, speed, pane animation, split animation, hyprland, sidebar animation</span> |

### 快速终端（Quick Terminal）

录制快速终端的快捷键，选择其主机，以及在失去焦点时是否隐藏。位于“设置”>“界面”>“Quick Terminal”。 <span hidden>quick terminal, quake, dropdown, drop down, hotkey window, floating terminal, global shortcut, summon</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-quick-terminal-shortcut" data-entry="Shortcut"></span>Shortcut（快捷键） | 录制用于在任意应用中显示或隐藏快速终端的按键。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>quick terminal shortcut, quick terminal hotkey, quick terminal hot key, quick terminal key, toggle quick terminal, shortcut, keyboard shortcut, hotkey, hot key, key, keys, record, toggle_quick_terminal, client.quick_terminal.toggle</span> |
| <span id="setting-quick-terminal-host" data-entry="Host"></span>Host（主机） | 在“本机（This Mac）”或远程主机上打开快速终端的会话。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>host, server, remote, this mac, session, quick-terminal, where</span> |
| <span id="setting-quick-terminal-close-when-focus-is-lost" data-entry="Close when focus is lost"></span>Close when focus is lost（失去焦点时关闭） | 点击其他窗口时隐藏快速终端，或使其保持置顶。<span hidden>In Settings &gt; Interface &gt; Quick Terminal.</span> <span hidden>focus, lose focus, click away, autohide, auto hide, hide, close, always on top, pin, stay on top, float, on, off</span> |

### 快速终端窗口（Quick Terminal Window）

选择快速终端在哪个显示器上打开、谁可以看到它以及它的外观。位于“设置”>“界面”>“Quick Terminal Window”。 <span hidden>quick terminal, customize quick terminal, window, panel, style</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-quick-terminal-window-open-on" data-entry="Open on"></span>Open on（打开位置） | 在鼠标所在的显示器、活动窗口所在的显示器或菜单栏所在的显示器上打开快速终端。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>display, screen, monitor, mouse, pointer, cursor, active window, front window, multiple displays, primary display, main display, menu bar</span> |
| <span id="setting-quick-terminal-window-toolbar" data-entry="Toolbar"></span>Toolbar（工具栏） | 始终显示快速终端的红绿灯按钮和窗格标题栏、悬停时显示，或将其隐藏。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>window controls, decorations, strip</span> |
| <span id="setting-quick-terminal-window-pin-to" data-entry="Pin to"></span>Pin to（固定到） | 贴靠顶部、左侧、右侧或底部边缘打开快速终端。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>pin, position, edge, side, top, bottom, left, right, quake, anchor, place</span> |
| <span id="setting-quick-terminal-window-width" data-entry="Width"></span>Width（宽度） | 设置固定后的快速终端占用的显示器宽度比例。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>width, size, percent, wide, pin</span> |
| <span id="setting-quick-terminal-window-height" data-entry="Height"></span>Height（高度） | 设置固定后的快速终端占用的显示器高度比例。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>height, size, percent, tall, pin</span> |
| <span id="setting-quick-terminal-window-hide-during-screen-sharing" data-entry="Hide during screen sharing"></span>Hide during screen sharing（屏幕共享时隐藏） | 在屏幕共享、录屏和截图中排除快速终端。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>screen sharing, screen share, recording, screenshot, capture, privacy, zoom, meet, presentation, on, off</span> |
| <span id="setting-quick-terminal-window-style" data-entry="Style"></span>Style（样式） | 与工作区窗口的窗格保持一致，或为快速终端指定独立外观。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>style, inherit, custom, look, appearance, own style, match windows, override</span> |
| <span id="setting-quick-terminal-window-pane-style" data-entry="Pane style"></span>Pane style（窗格样式） | 为快速终端单独指定舒适或紧凑的窗格间距。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>density, comfortable, compact, spacing, padding, custom</span> |
| <span id="setting-quick-terminal-window-transparency" data-entry="Transparency"></span>Transparency（透明度） | 设置主题色调在快速终端模糊背景上的淡出程度。<span hidden>In Settings &gt; Interface &gt; Quick Terminal Window.</span> <span hidden>transparency, transparent, opacity, opaque, translucent, see through, background, alpha, tint, custom</span> |

## 通用

### 应用版本（App Version）
检查、下载并安装 Rex.app 更新，以及选择接收更新的方式。位于“设置”>“通用”>“App Version”。 <span hidden>application, release, update, channel, upgrade, software update</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-app-version-software-update" data-entry="Software Update"></span>Software Update（软件更新） | 查看 Rex 是否为最新版本，检查更新，以及下载或安装更新。<span hidden>In Settings &gt; General &gt; App Version.</span> <span hidden>check for updates, check now, update now, up to date, latest version, current version, last checked, relaunch to update, restart to update, install update, download update, new version, sparkle</span> |
| <span id="setting-app-version-update-channel" data-entry="Update Channel"></span>Update Channel（更新通道） | 选择接收 Stable、Preview 或 Snapshot 更新。点击信息按钮可设置检查更新的频率以及是否自动下载并安装更新。<span hidden>In Settings &gt; General &gt; App Version.</span> <span hidden>bleeding edge, testing, snapshot, preview, stable, release channel, version, upgrade, automatic updates, auto update, auto download, background download, download new updates, install on quit, auto install, auto relaunch, auto restart, install updates automatically, silent update, unattended update, relaunch when idle, low data mode, hotspot, tethering, cellular, metered, expensive network, save data, download paused, check frequency, check interval, how often, update schedule, hourly, daily, weekly, every hour, every day, every week, manually, manual check, never check, stop checking, turn off update checks, disable update checks</span> |

### 客户端信息（Client Info）
选择此 Mac 在 Rex 服务端和命令行中的显示方式。位于“设置”>“通用”>“Client Info”。 <span hidden>client, device, identity, `rex client ls`, command line, cli</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-client-info-label" data-entry="Label"></span>Label（标签） | 在客户端列表中为此 Mac 命名，以便在 rex 命令中作为目标指定。<span hidden>In Settings &gt; General &gt; Client Info.</span> <span hidden>device label, client label, name, computer, identify, rename, rename this mac, this device, `-C`, target, targeting, client ls</span> |
| <span id="setting-client-info-remote-control" data-entry="Remote Control"></span>Remote Control（远程控制） | 允许 Rex 和其他客户端在此应用中执行操作。<span hidden>In Settings &gt; General &gt; Client Info.</span> <span hidden>remote, control, allow, allow actions, actions, command line, `rex do`, perform, security</span> |

### 应用图标（App Icon）
自定 Rex 的应用图标，以及在 Dock 和菜单栏中的图标可见性。位于“设置”>“通用”>“App Icon”。 <span hidden>app icon, application icon, dock icon, artwork</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-app-icon-app-icon" data-entry="App Icon"></span>App Icon（应用图标） | 为应用图标选择 Rexie（动态默认图标），或备选图标之一：Bright、Twilight、Vibe、Shell 或 Spookie。<span hidden>In Settings &gt; General &gt; App Icon.</span> <span hidden>app icon, application icon, dock icon, custom icon, alternate icon, bright, bright icon, twilight, twilight icon, light icon, dark icon, artwork, dynamic, dynamic icon, rexie, vibe, vibe icon, glowing prompt, prompt icon, terminal prompt icon, spook, spook icon, spookie, ghost icon, blue icon</span> |
| <span id="setting-app-icon-show-app-icon" data-entry="Show app icon"></span>Show app icon（显示应用图标） | 在 Dock 和菜单栏、仅 Dock，或未打开窗口时仅菜单栏中显示 Rex 图标。<span hidden>In Settings &gt; General &gt; App Icon.</span> <span hidden>dock and menu bar, dock only, menubar only, menu bar only, dock icon, hide dock icon, show dock icon, dock visibility, application switcher, app switcher, command tab, cmd tab, menubar, menu bar icon, status item, status bar, tray icon, hide menu bar icon, show menu bar icon, hide, show, visibility</span> |

### 启动（Startup）
选择 Rex 是否在登录时打开，以及启动时是否显示窗口。位于“设置”>“通用”>“Startup”。 <span hidden>launch, startup, start up, opening, background, login</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-startup-open-rex-at-login" data-entry="Open Rex at login"></span>Open Rex at login（登录时打开 Rex） | 登录这台 Mac 时打开 Rex。<span hidden>In Settings &gt; General &gt; Startup.</span> <span hidden>launch at login, open at login, start at login, login items, login item, autostart, auto start, start at boot, start with mac, run at startup</span> |
| <span id="setting-startup-show-a-window-when-rex-opens" data-entry="Show a window when Rex opens"></span>Show a window when Rex opens（Rex 打开时显示窗口） | 在 Rex 启动时自动打开工作区窗口。<span hidden>In Settings &gt; General &gt; Startup.</span> <span hidden>show window on launch, open window on startup, launch in background, hide window on launch, restore windows, start minimized</span> |

## 主题

### 浅色模式（Light Mode）
选择浅色外观下使用的主题调色板。位于“设置”>“主题”>“Light Mode”。 <span hidden>colors, colours, appearance, theme, palette, day, bright</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-light-mode-light-theme" data-entry="Light theme"></span>Light theme（浅色主题） | 选择在浅色模式下使用的自定、默认或内置调色板。<span hidden>In Settings &gt; Themes &gt; Light Mode.</span> <span hidden>day, bright, light colors, colour scheme, new light theme, edit light theme, customize light theme, duplicate light theme, fork light theme, delete light theme, theme customizer, ansi palette, ansi standard, ansi bright, terminal colors, preview, live preview, live update, pause preview, freeze, theme editor</span> |
| <span id="setting-light-mode-use-extended-theme-palette" data-entry="Use extended theme palette"></span>Use extended theme palette（使用扩展主题调色板） | 在浅色模式下使用主题的 16–255 号颜色；关闭时使用 xterm 标准调色板。<span hidden>In Settings &gt; Themes &gt; Light Mode.</span> <span hidden>extended palette, extended colors, extended colours, xterm, xterm palette, standard palette, color cube, colour cube, grayscale ramp, greyscale ramp, generated palette, palette-generate, compatibility, on, off</span> |

### 深色模式（Dark Mode）
选择深色外观下使用的主题调色板。位于“设置”>“主题”>“Dark Mode”。 <span hidden>colors, colours, appearance, theme, palette, night, dim</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-dark-mode-dark-theme" data-entry="Dark theme"></span>Dark theme（深色主题） | 选择在深色模式下使用的自定、默认或内置调色板。<span hidden>In Settings &gt; Themes &gt; Dark Mode.</span> <span hidden>night, dim, dark colors, colour scheme, new dark theme, edit dark theme, customize dark theme, duplicate dark theme, fork dark theme, delete dark theme, theme customizer, ansi palette, ansi standard, ansi bright, terminal colors, preview, live preview, live update, pause preview, freeze, theme editor</span> |
| <span id="setting-dark-mode-use-extended-theme-palette" data-entry="Use extended theme palette"></span>Use extended theme palette（使用扩展主题调色板） | 在深色模式下使用主题的 16–255 号颜色；关闭时使用 xterm 标准调色板。<span hidden>In Settings &gt; Themes &gt; Dark Mode.</span> <span hidden>extended palette, extended colors, extended colours, xterm, xterm palette, standard palette, color cube, colour cube, grayscale ramp, greyscale ramp, generated palette, palette-generate, compatibility, on, off</span> |

### 导入主题（Import Theme）
将 Ghostty 或 iTerm 调色板添加到自定主题中。位于“设置”>“主题”>“Import Theme”。 <span hidden>import, file, ghostty, iterm, itermcolors, palette, load, colors, colours, appearance, background, light, dark</span>

## 终端

### 版式（Typography）
预览并选择终端字体、字形、字号、字重与行高。位于“设置”>“终端”>“Typography”。 <span hidden>text, typeface, readability, typography preview, font preview</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-typography-terminal-font" data-entry="Terminal font"></span>Terminal font（终端字体） | 浏览等宽字体或所有已安装字体，以选择终端字体系列。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>font, family, typeface, monospace, menlo, font picker, monospaced fonts, all fonts</span> |
| <span id="setting-typography-font-size" data-entry="Font size"></span>Font size（字号） | 以点（pt）为单位调整终端文本大小。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>text size, larger, smaller, zoom, pt</span> |
| <span id="setting-typography-font-style" data-entry="Font style"></span>Font style（字形样式） | 选择终端字体的已安装字形，例如 Light 或 Book。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>face, variant, italic, oblique, regular, light, medium, semibold, book</span> |
| <span id="setting-typography-font-weight" data-entry="Font weight"></span>Font weight（字重） | 调整可变终端字体的笔画粗细。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>thickness, thin, light, medium, bold, heavy, variable font, wght</span> |
| <span id="setting-typography-line-height" data-entry="Line height"></span>Line height（行高） | 增加或减少终端各行之间的间距。<span hidden>In Settings &gt; Terminal &gt; Typography.</span> <span hidden>cell height, line spacing, leading, adjust-cell-height, ghostty, spacing, taller, compact</span> |

### 高级字体设置（Advanced Font Settings）
调整字符间距、连字、粗体与斜体、各自字面、合成字形、平滑度以及回退字体。从“版式”下的“高级字体设置”打开。位于“设置”>“终端”>“Advanced Font Settings”。 <span hidden>advanced font settings, advanced typography, advanced font options, advanced fonts, font rendering, text rendering, font options</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-advanced-font-settings-character-spacing" data-entry="Character spacing"></span>Character spacing（字符间距） | 以像素或百分比紧缩或加宽终端字符间距。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>letter spacing, kerning, tracking, cell width, adjust-cell-width, ghostty, maple mono, tighter, wider, pixels, percentage</span> |
| <span id="setting-advanced-font-settings-ligatures" data-entry="Ligatures"></span>Ligatures（连字） | 将如 `-&gt;` 和 `!=` 等字符组合连接为单个符号。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>font features, font-feature, calt, liga, arrows, operators, fira code, jetbrains mono</span> |
| <span id="setting-advanced-font-settings-render-bold-and-italic" data-entry="Render bold and italic"></span>Render bold and italic（渲染粗体与斜体） | 绘制粗体和斜体文本、仅绘制其中之一，或两者均不绘制。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>font-style-bold, font-style-italic, disable bold, no bold, never bold, disable italic, no italic, never italic, upright, bold face, italic face, font weight, regular, both, bold only, italic only, neither, bold, italic, ghostty</span> |
| <span id="setting-advanced-font-settings-bold-face" data-entry="Bold face"></span>Bold face（粗体字面） | 选择用于绘制粗体文本的终端字体字面。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>bold style, bold font, bold weight, heavy, semibold, style name, automatic, missing bold, operator mono, ghostty</span> |
| <span id="setting-advanced-font-settings-italic-face" data-entry="Italic face"></span>Italic face（斜体字面） | 选择用于绘制斜体文本的终端字体字面。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>italic style, italic font, oblique, cursive, style name, automatic, missing italic, ghostty</span> |
| <span id="setting-advanced-font-settings-bold-italic-face" data-entry="Bold italic face"></span>Bold italic face（粗斜体字面） | 选择用于绘制粗斜体文本的终端字体字面。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>bold italic style, bold oblique, style name, automatic, missing bold italic, ghostty</span> |
| <span id="setting-advanced-font-settings-force-bold-and-italic-styles" data-entry="Force bold and italic styles"></span>Force bold and italic styles（强制粗体与斜体样式） | 对不包含原生字形的字体使用合成粗体与斜体渲染。仅对缺少对应字形的字体显示。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>font-synthetic-style, synthetic style, synthesize, synthesized, pseudo bold, pseudo italic, fake bold, faux bold, fake italic, faux italic, oblique, slant, slanted, outline, emboldened, missing bold, missing italic, pixel font, bitmap font, monaco, ghostty</span> |
| <span id="setting-advanced-font-settings-font-smoothing" data-entry="Font smoothing"></span>Font smoothing（字体平滑） | 平滑终端文本的边缘。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>antialiasing, anti aliasing, text rendering, sharp, font-thicken, thicken</span> |
| <span id="setting-advanced-font-settings-fallback-fonts" data-entry="Fallback fonts"></span>Fallback fonts（回退字体） | 按优先顺序选择用于显示终端字体中缺失字符的回退字体。<span hidden>In Settings &gt; Terminal &gt; Advanced Font Settings.</span> <span hidden>fallback, font fallback, font-family, missing glyphs, missing characters, symbols, icons, nerd font, cjk, chinese, japanese, korean, emoji, font order, ghostty</span> |

### 颜色（Colors）
控制终端文本颜色与可读性。位于“设置”>“终端”>“Colors”。 <span hidden>colour, color, text, readability</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-colors-use-display-p3-color-space" data-entry="Use Display P3 color space"></span>Use Display P3 color space（使用 Display P3 色彩空间） | 将主题与程序颜色解析为 Display P3 色彩空间，类似于 Ghostty 的 window-colorspace。<span hidden>In Settings &gt; Terminal &gt; Colors.</span> <span hidden>p3, display p3, wide gamut, wide colour, color space, colour space, colorspace, window-colorspace, ghostty, srgb, saturated, vivid, on, off</span> |
| <span id="setting-colors-improve-text-contrast" data-entry="Improve text contrast"></span>Improve text contrast（提升文本对比度） | 调整低对比度文本与其背景的对比度；在使用主题调色板时生效。<span hidden>In Settings &gt; Terminal &gt; Colors.</span> <span hidden>minimum contrast, automatic, legibility, accessibility, unreadable, faint, pale, yellow, ansi, truecolor, theme, on, off</span> |
| <span id="setting-colors-force-theme-palette-for-text" data-entry="Force theme palette for text"></span>Force theme palette for text（对文本强制使用主题调色板） | 将 RGB 与扩展文本颜色映射到最接近的主题颜色，随后修正对比度。<span hidden>In Settings &gt; Terminal &gt; Colors.</span> <span hidden>force theme colors, force theme colours, remap, match colors, palette, ansi, rgb, truecolor, 256 colors, extended colors, replace, consistent, on, off</span> |
| <span id="setting-colors-bold-text-uses-bright-colors" data-entry="Bold text uses bright colors"></span>Bold text uses bright colors（粗体文本使用亮色） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 始终使用主题的亮色 ANSI 颜色绘制粗体文本，或仅对浅色/深色主题生效。<span hidden>In Settings &gt; Terminal &gt; Colors.</span> <span hidden>use bright colors for bold text, bold, bright, bold is bright, bold-is-bright, bold-color, bold color, bold colour, bright colors, bright colours, ansi, emphasis, highlight, ghostty, iterm, light, dark, light themes, dark themes, appearance, always, off</span> |

### 光标（Cursor）
预览并调整终端光标形状、闪烁、粗细、移动和着色器效果。位于“设置”>“终端”>“Cursor”。 <span hidden>caret, insertion, indicator, cursor preview</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-cursor-blink-speed" data-entry="Blink speed"></span>Blink speed（闪烁速度） | 选择关闭、较慢、正常、较快或自定以编辑闪烁间隔。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>flashing, steady, slow, fast, normal, off, custom</span> |
| <span id="setting-cursor-blink-interval" data-entry="Blink interval"></span>Blink interval（闪烁间隔） | 当闪烁速度设为自定时，以毫秒为单位设置光标闪烁的时间间隔。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>speed, duration, frequency, ms, custom</span> |
| <span id="setting-cursor-cursor-style" data-entry="Cursor style"></span>Cursor style（光标样式） | 选择方块（Block）、竖线（Bar）或下划线（Underline）光标。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>shape, beam, caret, block, bar, underline</span> |
| <span id="setting-cursor-adjust-thickness" data-entry="Adjust thickness"></span>Adjust thickness（调整粗细） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 设置光标的线条粗细，范围从 0.5 到 3 像素：即 Bar 和 Underline 的宽度，以及 Block 的边框。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>cursor thickness, width, weight, stroke, thick, thin, bold, pixels, px, slider, adjust-cursor-thickness, outline, border, hollow, inactive, unfocused</span> |
| <span id="setting-cursor-rounded-corners" data-entry="Rounded corners"></span>Rounded corners（圆角） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 将光标的边角圆滑处理，类似 macOS 文本光标。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>round, rounded cursor, corner radius, capsule, pill, soft, insertion point, square</span> |
| <span id="setting-cursor-smooth-movement" data-entry="Smooth movement"></span>Smooth movement（平滑移动） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 让光标在单元格之间平滑滑动，而不是直接跳转。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>animate, animation, glide, slide, smooth caret, motion, ease, cursor movement, jump</span> |
| <span id="setting-cursor-force-style" data-entry="Force style"></span>Force style（强制光标样式） | 忽略程序更改光标形状的请求。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>override, application, ignore, shape</span> |
| <span id="setting-cursor-cursor-shaders" data-entry="Cursor shaders"></span>Cursor shaders（光标着色器） | 在 Cursor shader 菜单中选择着色器以开启光标着色器，或选择 Off 以关闭。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>cursor trail, cursor effect, cursor animation, smear, glow, ghostty shader, custom-shader, shadertoy, on, off</span> |
| <span id="setting-cursor-cursor-shader" data-entry="Cursor shader"></span>Cursor shader（光标着色器） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 选择在终端光标后方绘制的拖尾效果（如 Warp、Comet 或 Blaze），或选择 Off。<span hidden>In Settings &gt; Terminal &gt; Cursor.</span> <span hidden>shader, trail style, effect, warp, sweep, comet, blaze, tapered, rainbow, gradient, frozen, off, none</span> |

### 键盘（Keyboard）
显示按键序列提示，并选择修饰键在终端输入中的行为。位于“设置”>“终端”>“Keyboard”。 <span hidden>input, keys, shortcuts, modifier</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-keyboard-show-key-sequence-hints" data-entry="Show key sequence hints"></span>Show key sequence hints（显示按键序列提示） | 在按下序列的首个按键（例如 tmux 风格的前缀键）后，显示可紧跟其后的后续按键。<span hidden>In Settings &gt; Terminal &gt; Keyboard.</span> <span hidden>which-key, which key, prefix, leader, chord, key sequence, popup, overlay, pill</span> |
| <span id="setting-keyboard-option-key" data-entry="Option key"></span>Option key（Option 键） | 选择 Option 键是发送 Alt 键信号还是输入特殊字符。<span hidden>In Settings &gt; Terminal &gt; Keyboard.</span> <span hidden>option, alt, meta, esc, escape, emacs, readline, tmux, compose, accents, special characters, left, right, ∫</span> |

### 滚动（Scrolling）
选择触控板和妙控鼠标滚动在终端历史中的移动方式。位于“设置”>“终端”>“Scrolling”。 <span hidden>scroll, scrollback, history, trackpad, touchpad</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-scrolling-smooth-scrolling" data-entry="Smooth scrolling"></span>Smooth scrolling（平滑滚动） | 在终端历史中按像素逐级滚动，而非整行跳跃。<span hidden>In Settings &gt; Terminal &gt; Scrolling.</span> <span hidden>smooth, pixel, precise, sub-line, fluid, momentum, inertia, trackpad, line by line, on, off</span> |

### 调整大小（Resizing）
选择窗格大小变动时终端文本的排版跟随方式。位于“设置”>“终端”>“Resizing”。 <span hidden>resize, window size, pane size</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-resizing-smooth-terminal-resizing" data-entry="Smooth terminal resizing"></span>Smooth terminal resizing（平滑调整终端大小） | 在窗格改变大小的当帧直接重排终端文本，无需等待服务端响应。<span hidden>In Settings &gt; Terminal &gt; Resizing.</span> <span hidden>smooth resize, resize, reflow, jitter, glitch, jump, flicker, live resize, resize preview, zoom, split, sidebar, window drag, drag, re-wrap, rewrap, on, off</span> |

### 选区（Selection）
预览选区颜色和圆角，并自定复制操作及其动画。位于“设置”>“终端”>“Selection”。 <span hidden>highlight, selected text, copy, colour, animation, selection preview</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-selection-copy-on-selection" data-entry="Copy on selection"></span>Copy on selection（选中文本时自动复制） | 选中终端文本后自动复制到剪贴板。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>automatic copy, clipboard, selection, mouse, on, off</span> |
| <span id="setting-selection-play-animation-on-copy" data-entry="Play animation on copy"></span>Play animation on copy（复制时播放动画） | 在选区上闪烁划过以确认每次复制操作。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>shine, highlight, sheen, glint, pulse, effect, feedback, motion, animate, on, off</span> |
| <span id="setting-selection-selection-foreground" data-entry="Selection foreground"></span>Selection foreground（选区前景色） | 选择选区内部的文本颜色。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>foreground, text color, colour, contrast</span> |
| <span id="setting-selection-selection-background" data-entry="Selection background"></span>Selection background（选区背景色） | 选择选中文本背后的填充颜色。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>background, highlight color, colour, fill</span> |
| <span id="setting-selection-rounded-corners" data-entry="Rounded corners"></span>Rounded corners（圆角） | 为终端文本选区应用圆角效果。<span hidden>In Settings &gt; Terminal &gt; Selection.</span> <span hidden>radius, rounding, square</span> |

### 权限（Permissions）
控制终端程序是否可以读取剪贴板或在其他应用中打开链接。位于“设置”>“终端”>“Permissions”。 <span hidden>privacy, links, clipboard, hyperlink, url, osc 8, command click, cmd click, open link, security, safety, custom scheme, url scheme</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-permissions-clipboard-read-access" data-entry="Clipboard read access"></span>Clipboard read access（剪贴板读取权限） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 选择是否允许焦点窗格中的程序读取剪贴板文本。<span hidden>In Settings &gt; Terminal &gt; Permissions.</span> <span hidden>OSC 52, osc52, paste, Neovim, nvim, remote, permission, ask, allow, deny</span> |
| <span id="setting-permissions-links-that-open-apps" data-entry="Links that open apps"></span>Links that open apps（打开应用的链接） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 打开如 `ssh://` 等会启动其他应用的链接时：打开前询问、始终打开或从不打开。<span hidden>In Settings &gt; Terminal &gt; Permissions.</span> <span hidden>ask, ask first, ask before opening, always open, never open, confirm, confirmation, prompt, allow, block, vscode, ssh, custom scheme, launch app, open app</span> |
| <span id="setting-permissions-trusted-links" data-entry="Trusted links"></span>Trusted links（受信任的链接） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 当通过“始终打开”添加条目后，检查并移除你此前选择始终打开的链接。<span hidden>In Settings &gt; Terminal &gt; Permissions.</span> <span hidden>always open, allowed links, allowlist, trusted apps, remembered, forget, remove, revoke, permissions</span> |

### 集成路径浏览器（Integrated Path Browser）
选择“插入路径”在光标处输入路径时列出的内容。位于“设置”>“终端”>“Integrated Path Browser”。 <span hidden>insert path, path browser, file picker, path picker, paths, files, folders, autocomplete, completion</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-integrated-path-browser-show-recently-used-paths" data-entry="Show recently used paths"></span>Show recently used paths（显示最近使用的路径） | 优先列出你最近选择的路径，该列表由同一主机上的所有会话共享。<span hidden>In Settings &gt; Terminal &gt; Integrated Path Browser.</span> <span hidden>recents, recent files, history, recently used, mru, frequent, remember, on, off</span> |

### 标题（Titles）
选择终端标签页和窗格标题栏的命名方式。位于“设置”>“终端”>“Titles”。 <span hidden>tab, window, pane, name, label</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-titles-prefer-generated-titles" data-entry="Prefer generated titles"></span>Prefer generated titles（优先使用生成的标题） | 显示正在运行的程序及其目录，而非 shell 设置的标题。<span hidden>In Settings &gt; Terminal &gt; Titles.</span> <span hidden>shell title, generated title, program name, process name, directory, working directory, path, ignore shell titles, always use generated titles, automatic, on, off</span> |

### 新建会话（New Sessions）

设置新会话启动时所在的文件夹。位于“设置”>“终端”>“New Sessions”。 <span hidden>new session, working directory, cwd, folder, directory, start in, default folder, default directory</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-new-sessions-default-folder" data-entry="Default folder"></span>Default folder（默认文件夹） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 选择新会话启动时所在的文件夹。<span hidden>In Settings &gt; Terminal &gt; New Sessions.</span> <span hidden>path, directory, folder, default folder, default directory, projects, git, code, home, tilde, choose directory, working directory, cwd</span> |

### Shell 设置（Shell）
选择打开新的本地终端时运行的命令。位于“设置”>“终端”>“Shell”。 <span hidden>startup, session, command line, login</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-shell-startup-command" data-entry="Startup command"></span>Startup command（启动命令） | 设置可执行文件与参数，留空则使用默认登录 shell。<span hidden>In Settings &gt; Terminal &gt; Shell.</span> <span hidden>shell, zsh, bash, fish, executable, arguments, launch, startup</span> |

## 远程主机

### 远程主机（Remote hosts）
添加、重新排序和管理远程 Rex 主机，查看连接状态，断开未使用的主机，回答 SSH 提示问题，在连接失败时重试，以及进行端口转发。位于“设置”>“远程主机”>“Remote hosts”。 <span hidden>remote, connections, machines, servers, add host, remove host, retry, disconnect host, connect host, pause host, stop connecting, turn off host, offline host, disable host, keep host, disconnected, host details, remote host status, remote host reconnect, connection warning, connection failure, host address, reorder hosts, host order, sort hosts, arrange hosts, move host up, move host down, drag hosts, ssh, ssh host, ssh passphrase, ssh password, host key, answer ssh question, waiting for an answer, needs your answer, finish setup, trust host, port forwarding, forward port, forwards, tunnel, ssh `-L`, localhost link</span>

### 在其他设备上安装 Rex（Install Rex on Other Devices）

获取 iPhone 和 iPad 版 Rex，或在另一台机器上设置服务端。位于“设置”>“远程主机”>“Install Rex on Other Devices”。 <span hidden>install, download, devices, get rex, setup, set up</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-install-rex-on-other-devices-use-on-ios-and-ipados" data-entry="Use on iOS and iPadOS"></span>Use on iOS and iPadOS（在 iOS 和 iPadOS 上使用） | 扫描二维码，从 App Store 获取 iPhone 和 iPad 版 Rex。<span hidden>In Settings &gt; Remote Hosts &gt; Install Rex on Other Devices.</span> <span hidden>iphone, ipad, app store, mobile, phone, tablet, ios app, qr code</span> |
| <span id="setting-install-rex-on-other-devices-set-up-a-new-server" data-entry="Set up a new server"></span>Set up a new server（设置新服务端） | 打开适用于 macOS、Linux 和 Windows 的安装指南。<span hidden>In Settings &gt; Remote Hosts &gt; Install Rex on Other Devices.</span> <span hidden>installation guide, linux, windows, macos, freebsd, documentation, docs</span> |

### SSH

选择 ssh 连接 `ssh://` 主机的方式，包括向其请求密钥的 SSH agent（例如 Secretive 或 1Password）。位于“设置”>“远程主机”>“SSH”。 <span hidden>ssh agent, agent, SSH_AUTH_SOCK, auth sock, agent socket, IdentityAgent, identity agent, ssh keys, keys, publickey, permission denied, authentication failed, Secretive, 1Password, Bitwarden, yubikey-agent, YubiKey, gpg-agent, GnuPG, system agent, custom agent</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-ssh-ssh-agent" data-entry="SSH agent"></span>SSH agent | ssh 查找 `ssh://` 主机密钥的来源：macOS agent、此 Mac 上的特定 agent 或自定套接字。<span hidden>In Settings &gt; Remote Hosts &gt; SSH.</span> <span hidden>system, macOS agent, Secretive, 1Password, Bitwarden, yubikey-agent, gpg-agent, custom</span> |
| <span id="setting-ssh-ssh-agent-socket" data-entry="SSH agent socket"></span>SSH agent socket（SSH agent 套接字） | 自定 agent 套接字的路径。<span hidden>In Settings &gt; Remote Hosts &gt; SSH.</span> <span hidden>socket path, SSH_AUTH_SOCK, custom agent, agent.sock</span> |
| <span id="setting-ssh-ssh-agent-status" data-entry="SSH agent status"></span>SSH agent status（SSH agent 状态） | 所选 agent 是否响应，以及其持有的密钥数量。<span hidden>In Settings &gt; Remote Hosts &gt; SSH.</span> <span hidden>check again, keys, ssh-add, not running, no keys</span> |

## 开发者

<div class="api-tags"><span class="api-tag developer"><a href="#setting-developer-developer-mode">Developer Mode</a></span></div>

显示用于开发和调试的设置项。位于“设置”>“开发者”。 <span hidden>advanced, debug, tools</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-developer-developer-mode" data-entry="Developer Mode"></span>Developer Mode（开发者模式） | 显示实验性功能、打字音效、本地 API 与 Web 客户端源设置。<span hidden>In Settings &gt; Developer.</span> <span hidden>enable, advanced, development, debugging</span> |

### 实验性功能（Experimental Features）
在启用“开发者模式”时体验未正式发布的特性。位于“设置”>“开发者”>“Experimental Features”。 <span hidden>experiment, beta, unfinished, labs</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-experimental-features-terminal-anchoring" data-entry="Terminal anchoring"></span>Terminal anchoring（终端锚定） | 将终端文本固定在每个窗格的顶部或底部。<span hidden>In Settings &gt; Developer &gt; Experimental Features. Needs Developer Mode.</span> <span hidden>anchor, terminal alignment, grid gravity, leftover row</span> |
| <span id="setting-experimental-features-new-quick-switcher" data-entry="New quick switcher"></span>New quick switcher（新版快速切换器） | 在“前往任意位置”中打开一个汇总所有会话、块和报告中进程的统一列表。<span hidden>In Settings &gt; Developer &gt; Experimental Features. Needs Developer Mode.</span> <span hidden>go to anything, go to session, view activity, switcher, command palette, cmd p, jump, navigate, panes, blocks, sessions, experiment</span> |
| <span id="setting-experimental-features-advanced-appearance" data-entry="Advanced appearance"></span>Advanced appearance（高级外观） | 自定义窗口透明度、模糊和非活动外观。<span hidden>In Settings &gt; Developer &gt; Experimental Features. Needs Developer Mode.</span> <span hidden>advanced appearance, advanced customization, window transparency, background blur, inactive appearance, experiment</span> |
| <span id="setting-experimental-features-connect-through-this-server-s-tailscale" data-entry="Connect through this server’s Tailscale"></span>Connect through this server’s Tailscale（通过此服务端的 Tailscale 连接） | 无需 Tailscale 应用，即可通过此服务端访问你已保存的 tailnet 主机。<span hidden>In Settings &gt; Developer &gt; Experimental Features. Needs Developer Mode.</span> <span hidden>tailscale, tailnet, outbound, connect out, remote host, magicdns, ts.net, experiment</span> |
| <span id="setting-experimental-features-rex-microphone" data-entry="Rex Microphone"></span>Rex Microphone（Rex 麦克风） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 将你的手机或其他 Rex 设备用作此 Mac 的麦克风和扬声器。<span hidden>In Settings &gt; Developer &gt; Experimental Features. Needs Developer Mode.</span> <span hidden>microphone, mic, speaker, phone, voice, dictation, audio, driver, experiment</span> |
| <span id="setting-experimental-features-use-superlogical-networking" data-entry="Use Superlogical Networking"></span>Use Superlogical Networking（使用 Superlogical 网络） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 使用 Superlogical 的实验性 tailcat 网络代替 Tailscale。<span hidden>In Settings &gt; Developer &gt; Experimental Features. Needs Developer Mode.</span> <span hidden>superlogical networking, networking, tailcat, relay, experiment</span> |

### 音效（Sounds）

在启用“开发者模式”时，为每次按键播放音效，并选择音效的听感。位于“设置”>“开发者”>“Sounds”。 <span hidden>sound, sounds, audio, typing, keyboard</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-sounds-play-typing-sounds" data-entry="Play typing sounds"></span>Play typing sounds（播放打字音效） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 在每个窗口中为每次按键播放音效。<span hidden>In Settings &gt; Developer &gt; Sounds. Needs Developer Mode.</span> <span hidden>typing sounds, key sounds, keyboard sounds, click, clack, keystroke, play, mute typing</span> |
| <span id="setting-sounds-typing-sound" data-entry="Typing sound"></span>Typing sound（打字音效） <span class="row-tags"><span class="api-tag channel">[Bleeding Edge](mac-settings.md#setting-app-version-update-channel)</span></span> | 开启打字音效时每个按键的声音。Soft 是一种轻敲声，其他选项听起来像机械键盘轴体。<span hidden>In Settings &gt; Developer &gt; Sounds. Needs Developer Mode.</span> <span hidden>play, keyboard, mechanical, switch, click, clack, thock, typing, cherry, cherry mx, gateron, topre, holy panda, buckling spring, alps, box navy, cream, alpaca, oreo, type joy, tealios</span> |

### 本地 API（Local API）
在启用“开发者模式”时检查本地服务端的 API 端点。位于“设置”>“开发者”>“Local API”。 <span hidden>local server, control api, development, connection</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-local-api-local-api-url" data-entry="Local API URL"></span>Local API URL（本地 API 地址） | 在启用“开发者模式”时查看并复制本地服务端端点。<span hidden>In Settings &gt; Developer &gt; Local API. Needs Developer Mode.</span> <span hidden>address, localhost, port, http, copy local endpoint, unix socket, socket path</span> |

### Web 客户端源（Web Client Origins）
管理获准建立 Rex WebSocket 流的浏览器来源（origins）。位于“设置”>“开发者”>“Web Client Origins”。 <span hidden>browser, web, websocket, security, cors</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-web-client-origins-allowed-origins" data-entry="Allowed origins"></span>Allowed origins（获准的来源） | 查看获准的来源，并移除不再需要的条目。<span hidden>In Settings &gt; Developer &gt; Web Client Origins. Needs Developer Mode.</span> <span hidden>allowlist, delete, remove, permissions</span> |
| <span id="setting-web-client-origins-origin-pattern" data-entry="Origin pattern"></span>Origin pattern（来源模式） | 输入浏览器源或通配符子域名，在 Rex 服务端重启后允许其接入。<span hidden>In Settings &gt; Developer &gt; Web Client Origins. Needs Developer Mode.</span> <span hidden>add origin, allowed origin, wildcard, subdomain, domain, https, web client</span> |
