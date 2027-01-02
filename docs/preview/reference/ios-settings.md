> 原文：https://www.superlogical.com/rex/docs/preview/reference/ios-settings
> 原文版本：a5e918a7838b（抓取于 2027-01-02）

# iOS 设置

本页列出 Rex for iOS 1.0.5 Preview 2530 中的所有设置项及其所在位置。

<div class="reference-page settings" hidden></div>

## 通用

选择此设备在 Rex 服务端中的显示方式、允许远程控制，以及选择应用图标。位于“设置”>“通用”。 <span hidden>app, client info, device, preferences, basics</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-general-label" data-entry="Label"></span>Label（标签） | 客户端信息 · 选择此设备在 Rex 服务端与命令行中的显示名称。<span hidden>In Settings &gt; General.</span> <span hidden>client label, client name, device name, rename device, `rex client ls`, identify, nickname</span> |
| <span id="setting-general-remote-control" data-entry="Remote Control"></span>Remote Control（远程控制） | 客户端信息 · 允许 Rex 和其他客户端在此应用中执行操作。<span hidden>In Settings &gt; General.</span> <span hidden>remote, control, actions, cli, `rex do`, automation, allow</span> |
| <span id="setting-general-app-icon" data-entry="App Icon"></span>App Icon（应用图标） | 应用图标 · 为主屏幕选择 Rexie、Bright、Twilight、Vibe、Shell 或 Spookie 图标。<span hidden>In Settings &gt; General.</span> <span hidden>app icon, home screen icon, alternate icon, custom icon, change icon, rexie, default icon, bright, twilight, vibe, shell icon, spook, spookie, ghost, terminal prompt, dark icon, light icon</span> |

## 界面

选择配色方案、主题色调、窗格以及窗格移动方式。位于“设置”>“界面”。 <span hidden>display, automatic, system, light, dark, animation, motion</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-interface-color-scheme" data-entry="Color Scheme"></span>Color Scheme（配色方案） | 外观 · 使用自动、浅色或深色外观。<span hidden>In Settings &gt; Interface.</span> <span hidden>appearance, display, system, device, mode, automatic, light mode, dark mode</span> |
| <span id="setting-interface-tint-with-theme" data-entry="Tint with Theme"></span>Tint with Theme（随主题着色） | 外观 · 匹配终端颜色或使用标准 iOS 颜色。<span hidden>In Settings &gt; Interface.</span> <span hidden>theme tint, use theme tint, tinting, matching, neutral, system colors, on, off</span> |
| <span id="setting-interface-closing-last-tab" data-entry="Closing Last Tab"></span>Closing Last Tab（关闭最后一个标签页） | 标签页 · 最后一个标签页关闭时，关闭会话，或保留一个没有标签页的会话。<span hidden>In Settings &gt; Interface.</span> <span hidden>when the last tab closes, close last tab, last tab, final tab, empty session, keep session open, keep session, close session, destroy session, end session, session closes, no tabs</span> |
| <span id="setting-interface-match-program-backgrounds" data-entry="Match Program Backgrounds"></span>Match Program Backgrounds（匹配程序背景） | 窗格 · 使用全屏程序的背景为屏幕着色。<span hidden>In Settings &gt; Interface.</span> <span hidden>tint, screen color, header color, terminal background, program background, editor, full screen, tui, neovim, vim, extend, blend, match terminal</span> |

## 主题

为每种外观选择终端颜色。位于“设置”>“主题”。 <span hidden>palette, color scheme, light, dark</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-themes-light-theme" data-entry="Light Theme"></span>Light Theme（浅色主题） | 浅色模式 · 选择浅色外观下的终端调色板。<span hidden>In Settings &gt; Themes.</span> <span hidden>colors, day, scheme, light mode</span> |
| <span id="setting-themes-dark-theme" data-entry="Dark Theme"></span>Dark Theme（深色主题） | 深色模式 · 选择深色外观下的终端调色板。<span hidden>In Settings &gt; Themes.</span> <span hidden>colors, night, scheme, dark mode</span> |
| <span id="setting-themes-custom-themes" data-entry="Custom Themes"></span>Custom Themes（自定主题） | 新增浅色或深色主题、复制现有主题或从 Ghostty / iTerm 导入，以及通过菜单编辑或删除自定主题。<span hidden>In Settings &gt; Themes.</span> <span hidden>add theme, new theme, create theme, new light theme, new dark theme, custom theme, edit theme, duplicate theme, fork, copy theme, delete theme, import theme, ghostty theme, paste theme, theme file, iterm, itermcolors, theme editor, colors, ansi, palette</span> |

## 终端

配置字体、文本颜色、光标、滚动、调整大小与标题。位于“设置”>“终端”。 <span hidden>shell, console, text, display</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-terminal-terminal-font" data-entry="Terminal Font"></span>Terminal Font（终端字体） | 版式 · 选择终端的字体系列。<span hidden>In Settings &gt; Terminal.</span> <span hidden>font, typeface, monospace, family, menlo, sf mono, system font, jetbrains mono, geist mono, iosevka, ioskeley mono, roboto mono, condensed, narrow</span> |
| <span id="setting-terminal-font-size" data-entry="Font Size"></span>Font Size（字号） | 版式 · 设置此设备上的终端文本大小。<span hidden>In Settings &gt; Terminal.</span> <span hidden>text size, bigger, larger, smaller, zoom, points, pt</span> |
| <span id="setting-terminal-line-height" data-entry="Line Height"></span>Line Height（行高） | 版式 · 增加或减少终端行与行之间的间距。<span hidden>In Settings &gt; Terminal.</span> <span hidden>line spacing, cell height, leading, adjust-cell-height, taller, compact, spacing, percent</span> |
| <span id="setting-terminal-improve-text-contrast" data-entry="Improve Text Contrast"></span>Improve Text Contrast（提升文本对比度） | 颜色 · 调整低对比度文本与其背景的对比度；在强制使用主题调色板时生效。<span hidden>In Settings &gt; Terminal.</span> <span hidden>minimum contrast, automatic, legibility, readability, accessibility, unreadable, faint, pale, colors, on, off</span> |
| <span id="setting-terminal-force-theme-palette-for-text" data-entry="Force Theme Palette for Text"></span>Force Theme Palette for Text（对文本强制使用主题调色板） | 颜色 · 将 RGB 与扩展文本颜色映射到最接近的主题颜色，随后修正对比度。<span hidden>In Settings &gt; Terminal.</span> <span hidden>force theme colors, 256 colors, truecolor, rgb, ansi, extended colors, nearest, palette</span> |
| <span id="setting-terminal-bold-text-uses-bright-colors" data-entry="Bold Text Uses Bright Colors"></span>Bold Text Uses Bright Colors（粗体文本使用亮色） | 颜色 · 始终使用主题的亮色 ANSI 颜色绘制粗体文本，或仅对浅色/深色主题生效。<span hidden>In Settings &gt; Terminal.</span> <span hidden>bold, bright, bold is bright, bold-is-bright, bold color, bold colour, bright colors, ansi, emphasis, light themes, dark themes, always, off</span> |
| <span id="setting-terminal-cursor-style" data-entry="Cursor Style"></span>Cursor Style（光标样式） | 光标 · 选择方块、竖线或下划线光标。<span hidden>In Settings &gt; Terminal.</span> <span hidden>cursor, caret, shape, block, bar, beam, underline</span> |
| <span id="setting-terminal-blink-speed" data-entry="Blink Speed"></span>Blink Speed（闪烁速度） | 光标 · 让光标慢速、正常、快速闪烁或完全不闪烁。<span hidden>In Settings &gt; Terminal.</span> <span hidden>cursor, blink, blinking, flash, solid, steady, off, slow, fast</span> |
| <span id="setting-terminal-adjust-thickness" data-entry="Adjust Thickness"></span>Adjust Thickness（调整粗细） | 光标 · 设置光标的线条粗细，范围从 0.5 到 3 像素：即 Bar 和 Underline 的宽度，以及 Block 的边框。<span hidden>In Settings &gt; Terminal.</span> <span hidden>cursor, cursor thickness, width, weight, stroke, thick, thin, pixels, px, slider, adjust-cursor-thickness, outline, border, hollow, inactive, unfocused</span> |
| <span id="setting-terminal-rounded-corners" data-entry="Rounded Corners"></span>Rounded Corners（圆角） | 光标 · 将光标的边角圆滑处理，类似 macOS 文本光标。<span hidden>In Settings &gt; Terminal.</span> <span hidden>cursor, round, rounded cursor, corner radius, capsule, pill, soft, square</span> |
| <span id="setting-terminal-smooth-movement" data-entry="Smooth Movement"></span>Smooth Movement（平滑移动） | 光标 · 让光标在单元格之间平滑滑动，而不是直接跳转。<span hidden>In Settings &gt; Terminal.</span> <span hidden>cursor, animate, animation, glide, slide, smooth, motion, ease, jump</span> |
| <span id="setting-terminal-force-style" data-entry="Force Style"></span>Force Style（强制光标样式） | 光标 · 当程序请求更改光标样式时，保持你设定的样式。<span hidden>In Settings &gt; Terminal.</span> <span hidden>cursor, override, ignore, lock, shape, decscusr</span> |
| <span id="setting-terminal-cursor-shader" data-entry="Cursor Shader"></span>Cursor Shader（光标着色器） | 光标 · 在光标移动时在其后方绘制拖尾着色器效果（如 Warp、Comet 或 Blaze），或关闭着色器。<span hidden>In Settings &gt; Terminal.</span> <span hidden>cursor, cursor shaders, cursor trail, cursor effect, cursor animation, smear, glow, warp, sweep, comet, blaze, tapered, rainbow, gradient, frozen, ghostty shader, custom-shader, shadertoy, shader, off</span> |
| <span id="setting-terminal-smooth-scrolling" data-entry="Smooth Scrolling"></span>Smooth Scrolling（平滑滚动） | 滚动 · 平滑滚动历史记录，而非按单行滚动。<span hidden>In Settings &gt; Terminal.</span> <span hidden>scroll, scrollback, history, pixel, fling, momentum, drag</span> |
| <span id="setting-terminal-smooth-terminal-resizing" data-entry="Smooth Terminal Resizing"></span>Smooth Terminal Resizing（平滑调整终端大小） | 调整大小 · 在终端改变大小后立即重排文本。<span hidden>In Settings &gt; Terminal.</span> <span hidden>smooth resize, resizing, reflow, re-wrap, rewrap, rotation, rotate, orientation, jitter, jump, flicker, stage manager, split view, preview, on, off</span> |
| <span id="setting-terminal-prefer-generated-titles" data-entry="Prefer Generated Titles"></span>Prefer Generated Titles（优先使用生成的标题） | 标题 · 显示正在运行的程序及其目录，而非 shell 标题。<span hidden>In Settings &gt; Terminal.</span> <span hidden>titles, tab title, window title, program name, directory, shell title, osc, rename</span> |

## 键盘

配置屏幕键盘、硬件键盘的按键重复以及按键栏。位于“设置”>“键盘”。 <span hidden>input, typing, accessory, shortcuts, on-screen keyboard, software keyboard</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-keyboard-autocorrect" data-entry="Autocorrect"></span>Autocorrect（自动更正） | 屏幕键盘 · 允许键盘自动更正和预测词语。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>typing, auto correction, autocorrection, predictive text, spelling</span> |
| <span id="setting-keyboard-keep-keyboard-open" data-entry="Keep Keyboard Open"></span>Keep Keyboard Open（保持键盘展开） | 屏幕键盘 · 返回终端时重新展开键盘。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>keyboard, background, reopen, restore, focus</span> |
| <span id="setting-keyboard-open-keyboard-manually" data-entry="Open Keyboard Manually"></span>Open Keyboard Manually（手动打开键盘） | 屏幕键盘 · 点击终端时保持键盘收起，通过键盘按钮手动打开。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>tap, tap to type, keyboard button, closed, hidden, show keyboard, key bar, keybar, manual</span> |
| <span id="setting-keyboard-key-repeat" data-entry="Key Repeat"></span>Key Repeat（按键重复） | 硬件键盘 · 在外接键盘上按住按键时重复输入。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>hardware keyboard, magic keyboard, external keyboard, hold, held, repeating, backspace, delete, arrows, accessibility</span> |
| <span id="setting-keyboard-delay-until-repeat" data-entry="Delay Until Repeat"></span>Delay Until Repeat（重复前延迟） | 硬件键盘 · 按住按键多长时间后开始重复输入。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>hardware keyboard, key repeat, delay, wait, hold, seconds, speed</span> |
| <span id="setting-keyboard-key-repeat-interval" data-entry="Key Repeat Interval"></span>Key Repeat Interval（按键重复间隔） | 硬件键盘 · 按住按键时重复输入的速率。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>hardware keyboard, key repeat, rate, speed, fast, slow, seconds, interval</span> |
| <span id="setting-keyboard-repeat-held-letters" data-entry="Repeat Held Letters"></span>Repeat Held Letters（重复按住的字母） | 硬件键盘 · 重复输入按住的字母，而非显示变音符号菜单。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>hardware keyboard, accents, accented, accent menu, alternate characters, diacritics, long press, press and hold, letters, symbols</span> |
| <span id="setting-keyboard-key-bar-layout" data-entry="Key Bar Layout"></span>Key Bar Layout（按键栏布局） | 按键栏 · 排列、隐藏和重新排序按键栏的内置按键。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>arrows, escape, tab, control, option, shift, paste, home, end, page up, page down, delete, return, rearrange, reorder, hide keys</span> |
| <span id="setting-keyboard-shortcut-groups" data-entry="Shortcut Groups"></span>Shortcut Groups（快捷键分组） | 按键栏 · 添加 Control 快捷键、功能键以及自定按键。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>function keys, f1, ctrl, control, custom keys, slash commands, hotkeys, accessory</span> |
| <span id="setting-keyboard-characters" data-entry="Characters"></span>Characters（字符按键） | 选择标点符号按键。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>punctuation, shell characters, symbols, tilde, pipe, slash</span> |
| <span id="setting-keyboard-use-symbols" data-entry="Use Symbols"></span>Use Symbols（使用符号） | 按键栏 · 显示符号而非缩写的按键名称。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>keyboard, key bar, icons, control, option, shift</span> |
| <span id="setting-keyboard-repeat-delay" data-entry="Repeat Delay"></span>Repeat Delay（重复延迟） | 摇杆 · 按住摇杆多长时间后开始重复输入。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>joystick, arrow knob, hold, held, wait, seconds, overshoot, skips</span> |
| <span id="setting-keyboard-up-and-down-interval" data-entry="Up and Down Interval"></span>Up and Down Interval（上下重复间隔） | 摇杆 · 按住上或下方向键时的重复速率。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>joystick, up arrow, down arrow, vertical, history, list, menu, options, selector, speed, slow, fast, overshoot</span> |
| <span id="setting-keyboard-left-and-right-interval" data-entry="Left and Right Interval"></span>Left and Right Interval（左右重复间隔） | 摇杆 · 按住左或右方向键时的重复速率。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>joystick, left arrow, right arrow, horizontal, cursor movement, pages, speed, slow, fast, overshoot</span> |
| <span id="setting-keyboard-haptic-feedback" data-entry="Haptic Feedback"></span>Haptic Feedback（触觉反馈） | 按键栏 · 按下按键栏按钮时感受轻微触感反馈。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>keyboard, vibration, vibrate, touch</span> |
| <span id="setting-keyboard-command-palette" data-entry="Command Palette"></span>Command Palette（命令面板说明） | 按键栏 · 了解如何打开命令以及使用修饰键。<span hidden>In Settings &gt; Keyboard.</span> <span hidden>keyboard, shortcuts, command shift p, control, option, shift, paste</span> |

## 远程主机

管理已保存的主机、连接、端口转发以及每台主机启动的 shell。位于“设置”>“远程主机”。 <span hidden>server, add, pair, connect, reconnect, edit, delete, remove, startup command, shell, default shell, login shell, nushell, zsh, fish, port forwarding, forward, forwards, tunnel, localhost, ssh `-L`</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-remote-hosts-ssh-key" data-entry="SSH Key"></span>SSH Key（SSH 密钥） | 创建或导入 Rex 登录 `ssh://` 主机所用的密钥，以及其受信任的主机密钥。<span hidden>In Settings &gt; Remote Hosts.</span> <span hidden>ssh, key, private key, public key, authorized_keys, secure enclave, import, passphrase, ed25519, ecdsa, host key, fingerprint, known hosts, trust</span> |

## Tailscale

登录 Rex 内置的 Tailscale 即可无需 Tailscale 应用而访问 tailnet 主机、查看其账户或退出登录。位于“设置”>“Tailscale”。 <span hidden>tailnet, vpn, wireguard, magicdns, ts.net, sign in, sign out, log out, account</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-tailscale-connection" data-entry="Connection"></span>Connection（连接） | 连接后，查看此设备的地址、中继，以及 Rex 访问每台设备的方式。<span hidden>In Settings &gt; Tailscale.</span> <span hidden>address, relay, derp, peers, connections, devices, udp, direct</span> |
| <span id="setting-tailscale-use-built-in-tailscale" data-entry="Use Built-in Tailscale"></span>Use Built-in Tailscale（使用内置 Tailscale） | 高级 · 登录后，关闭或重新开启 Rex 内置的 Tailscale。<span hidden>In Settings &gt; Tailscale.</span> <span hidden>turn off, turn on, disable, enable, stop tailscale</span> |
| <span id="setting-tailscale-use-this-device-s-vpn" data-entry="Use This Device’s VPN"></span>Use This Device’s VPN（使用此设备的 VPN） | 高级 · 在其他 VPN 或代理应用开启时，让内置 Tailscale 通过它连接，而不是绕开它。<span hidden>In Settings &gt; Tailscale.</span> <span hidden>proxy, other vpn, route through, system routing, corporate vpn, bypass</span> |
| <span id="setting-tailscale-send-logs-to-tailscale" data-entry="Send Logs to Tailscale"></span>Send Logs to Tailscale（发送日志到 Tailscale） | 高级 · 让内置 Tailscale 将日志发送到 Tailscale。启用网络流日志的 tailnet 需要此设置。<span hidden>In Settings &gt; Tailscale.</span> <span hidden>logging, flow logs, network flow logs, audit logs, logging required, diagnostics</span> |
| <span id="setting-tailscale-control-server" data-entry="Control Server"></span>Control Server（控制服务器） | 高级 · 查看内置 Tailscale 登录所用的控制服务器（例如 Headscale）。退出后重新登录可更改该设置。<span hidden>In Settings &gt; Tailscale.</span> <span hidden>headscale, self-hosted, login server, coordination server, control url</span> |
| <span id="setting-tailscale-preferred-hostname" data-entry="Preferred Hostname"></span>Preferred Hostname（首选主机名） | 选择此设备在 tailnet 中的名称。<span hidden>In Settings &gt; Tailscale.</span> <span hidden>machine name, tailnet name, magicdns name, rex-iphone, rex-ipad</span> |

## 开发者模式

开发者 · 启用对高级设置的访问。位于“设置”>“开发者模式”。 <span hidden>developer, debug, diagnostics</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-developer-mode-network-diagnostics" data-entry="Network Diagnostics"></span>Network Diagnostics（网络诊断） | 在开启“开发者模式”时，在屏幕上悬浮显示网络路径与主机连接状态，并记录内置 Tailscale 的行为。<span hidden>In Settings &gt; Developer Mode. Needs Developer Mode.</span> <span hidden>debug, network, path, wi-fi, cellular, reconnect, overlay, tailscale log, sign in failed</span> |
| <span id="setting-developer-mode-microphone" data-entry="Microphone"></span>Microphone（麦克风） | 麦克风与扬声器 · 当程序请求时，自动将手机用作主机的麦克风。<span hidden>In Settings &gt; Developer Mode. Needs Developer Mode.</span> <span hidden>microphone, mic, voice, dictation, claude, push to talk, audio, automatic</span> |
| <span id="setting-developer-mode-speaker" data-entry="Speaker"></span>Speaker（扬声器） | 麦克风与扬声器 · 为同时有音频输出的语音程序启用。<span hidden>In Settings &gt; Developer Mode. Needs Developer Mode.</span> <span hidden>speaker, sound, audio, playback, voice, output, rex speaker</span> |
| <span id="setting-developer-mode-suggest-recent-screenshots" data-entry="Suggest Recent Screenshots"></span>Suggest Recent Screenshots（建议最近截图） | 实验性 · 在开启“开发者模式”且撰写输入界面打开时，提示附加刚拍摄的截图。<span hidden>In Settings &gt; Developer Mode. Needs Developer Mode.</span> <span hidden>screenshot, screen shot, capture, photos, photo library, attach, attachment, composer, image, suggestion, experimental</span> |

## 关于

关于 · 查看 App 的版本和设备信息，并可将其复制以用于提交错误报告。位于“设置”>“关于”。 <span hidden>version, build, commit, device, model, ios, system, bug report, feedback, copy version info, copy debug info, diagnostics, support, license, open source, acknowledgements, fonts</span>

## 调试

调试 · 选择“活动”行布局、检查 Hub 以及导出日志。位于“设置”>“调试”。 <span hidden>debug build, internal, testing, tools</span>

| 设置项 | 说明 |
| --- | --- |
| <span id="setting-debug-activity-row-layout" data-entry="Activity Row Layout"></span>Activity Row Layout（活动行布局） | 活动行 · 选择会话列表在显示“活动”时如何布局标签页行。<span hidden>In Settings &gt; Debug.</span> <span hidden>activity, row, layout, session name, sessions list, style</span> |
| <span id="setting-debug-waiting-cover" data-entry="Waiting Cover"></span>Waiting Cover（等待遮罩） | Waiting Cover · 为每个终端强制显示连接中、重新连接中或失败状态。<span hidden>In Settings &gt; Debug.</span> <span hidden>loading, reconnecting, offline, preview, disconnected, cover, pill</span> |
| <span id="setting-debug-hub" data-entry="Hub"></span>Hub（Hub） | Hub · 查看每个服务端的连接状态，并统计 Hub 的会话与请求数。<span hidden>In Settings &gt; Debug.</span> <span hidden>sync, connection, servers, sessions, demands, structure, content</span> |
| <span id="setting-debug-export-log" data-entry="Export Log"></span>Export Log（导出日志） | 日志 · 导出日志、添加标记以及复制调试信息。<span hidden>In Settings &gt; Debug.</span> <span hidden>log, export, share, mark, note, debug info</span> |
