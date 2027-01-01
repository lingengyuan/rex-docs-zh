> 原文：https://www.superlogical.com/rex/docs/preview/security/privacy
> 原文版本：ba12264e009d（抓取于 2027-01-01）

# 隐私与遥测

**Rex 不收集遥测数据。** 它不包含使用分析数据，没有自带的崩溃报告功能，也没有账户或许可证检查。

本页详细列出 Rex 各组件发起的所有网络连接、连接时机以及发送的内容。[网络端点](#网络端点)一节列出了 Rex 可能连接的每个主机与端口及触发条件。在 Rex 内部运行的程序不属于此范围。它们会建立各自独立的网络连接，不受我们的控制。

本页内容由人工维护。若此处有任何错误，请遵循[汉隆剃刀（Hanlon's razor）](https://en.wikipedia.org/wiki/Hanlon%27s_razor)原则：假设这是疏忽而非恶意，并向我们报告以便修正。

## Rex Mac 客户端

### 检查更新

Rex Mac 客户端大约每天检查一次新版本（Snapshot 通道约为每小时一次），方法是从 `blob.superlogical.com` 下载带签名的版本发布订阅源。仅当距离上次检查已过去相应时间时，才会在启动时检查。更新检查无法关闭。

每次检查仅发送常规 Web 请求所包含的内容：

- 你的 IP 地址。
- 包含应用名称与版本、Sparkle 版本以及 `(macOS)` 的 User-Agent。

它不会发送账户信息、设备标识符、系统配置概要，也不会发送关于你如何使用 Rex 的任何信息。

只有当你打开某版本的发行说明时，Rex 才会从 `blob.superlogical.com` 获取该发行说明。该请求仅包含产品名称与版本号。

### 本地服务端

Rex Mac 客户端会在你的 Mac 上运行一个 Rex 服务端，并通过 Unix 套接字与其通信，因此该流量永远不会离开你的机器。应用在启动服务端时不会开启任何网络监听器或 Tailscale。

### 远程服务端

Rex Mac 客户端仅连接至你主动添加的服务器。它会保持与这些服务器的连接并在启动时自动重新连接，直到你将其移除为止。它不会在你的局域网中搜寻服务器。

## Rex iOS 客户端

Rex iOS 客户端自身不收集遥测数据。Apple 会为每个应用收集部分数据，且仅在你允许的情况下才会与 Superlogical 共享。

### 崩溃报告与分析数据

如果在**“设置”>“隐私与安全性”>“分析与改进”**中开启了**“与 App 开发者共享”**，Apple 会向我们发送：

- 崩溃报告，包含设备型号、iOS 版本、应用版本以及崩溃发生在 Rex 代码中的具体位置。
- 诊断数据，例如无响应卡死、启动缓慢，以及电池或磁盘高负荷使用情况。
- App Store 分析数据，例如使用会话数与活跃设备数。此数据会与其他用户的数据汇聚统计，无法识别到任何具体个人。

这些数据均不包含任何额外的应用特定元数据，例如你的服务器列表、名称、会话布局、终端内容等。它仅为所有 App Store 应用通用的常规应用数据。关闭**“与 App 开发者共享”**后，Apple 不会向我们发送其中的任何数据。

无论该设置如何，Apple 总是会报告 Rex 的下载次数，所有应用均是如此。

如果你使用 TestFlight 构建版本（预览发布版本），无论**“与 App 开发者共享”**设置如何，TestFlight 都会向我们发送崩溃报告以及你提交的任何反馈。这是 TestFlight 的固有要求。

### 更新

Rex iOS 客户端本身从不检查更新。App Store 或 TestFlight 会负责对其进行更新。仅当你打开 **What's New** 时，它才会获取发行说明。

### Tailscale

Rex iOS 客户端拥有自己的[内置 Tailscale](../../reference/ios-settings.md#tailscale)，在你于 **Settings > Tailscale** 中登录之前处于关闭状态。开启后，它会连接到 Tailscale 的服务器（或你选择的控制服务器）以及 tailnet 上的其他设备，与任何 Tailscale 设备相同。

仅当你开启 [Send Logs to Tailscale](../../reference/ios-settings.md#setting-tailscale-send-logs-to-tailscale) 时，它才会将日志发送到 Tailscale。开启了网络流日志的 tailnet 需要此设置。Superlogical 无法看到这些日志。

### 远程服务端

Rex iOS 客户端仅连接至你主动添加的服务器，与 Rex Mac 客户端的方式一致。它不会在你的局域网中搜寻服务器。

## Rex Windows 客户端

Rex Windows 客户端仍处于测试阶段，因此仅提供 Preview 和 Snapshot 版本。它发起的连接类型与 Rex Mac 客户端相同。

### 更新

Rex Windows 客户端大约每天检查一次新版本（Snapshot 通道约为每小时一次），方法是从 `blob.superlogical.com` 下载带签名的版本发布订阅源。仅当距离上次检查已过去相应时间时，才会在启动时检查。

每次检查发送你的 IP 地址，以及包含应用名称、版本和 `(Windows)` 的 User-Agent。

与 Rex Mac 客户端一样，只有当你在 **Settings > Server** 中选择某个服务端通道时，它才会向 `blob.superlogical.com` 查询该通道；只有当你打开发行说明时，才会获取发行说明。

### 本地服务端

Rex Windows 客户端会在你的 PC 上运行一个 Rex 服务端，并通过只有你的账户才能打开的命名管道与其通信。应用在启动服务端时不会开启任何网络监听器或 Tailscale。

### 远程服务端

Rex Windows 客户端仅连接至你主动添加的服务器。它会保持与这些服务器的连接并在启动时自动重新连接，直到你将其移除为止。

## Rex 服务端（全平台）

在默认设置下，Rex 服务端与 `rex` CLI 不会建立任何出站连接。

### 更新

服务端本身从不检查更新。

在 Linux 和 FreeBSD 上，系统的包管理器会从 `pkgs.superlogical.com` 将其与其他软件包一同更新。安装脚本会从 `pkgs.superlogical.com` 和 `blob.superlogical.com` 下载。

使用 Nix 时，你的 flake 在更新时会从 `pkgs.superlogical.com` 和 `blob.superlogical.com` 获取 Rex。

在 Windows 上，WinGet 会检查 `pkgs.superlogical.com` 上的 Rex WinGet 源并从 `blob.superlogical.com` 下载，但仅在 `winget` 命令中通过 `--source rex` 指定该源时才会发生。

这些请求仅发送包管理器或 Nix 通常发送的内容，例如你的 IP 地址及其 User-Agent。

`winget list` 和 `winget upgrade` 通常会向各个源发送 PC 上已安装程序的产品代码、名称和发布者。Rex 的 WinGet 源声明不支持这些字段，因此 WinGet 会在搜索中排除这些信息，该源永远不会获悉你还安装了哪些软件。它仅根据 Rex 的发布版本列表返回响应，且不会记录接收到的搜索请求。

### 远程服务端

CLI 仅在你通过 `--server`、`REX_SERVER`、`rex home` 或 `rex hosts` 明确指定另一台服务器时，才会连接至该服务器。

### 通过 SSH 安装

`rex server install ssh://HOST` 会在你的机器上从 `pkgs.superlogical.com` 下载安装脚本，然后通过 SSH 在 HOST 上运行。随后 HOST 会按照安装脚本的常规方式下载 Rex。

### 配对

配对是 Rex 内置的一套机制，让客户端或服务端从任意网络连接到另一台 Rex 服务端，无需 VPN、开放端口或账户。

配对基于 Tailscale 的 [Tailcat](https://tailscale.com/tailcat) 系统实现，无需注册账户。它通过一个全局中继建立初始连接。如果之后能直连，连接会切换为直连。

双方之间的流量采用端到端加密。中继主机能看到双方的 IP 地址、公钥以及发送的数据量（字节），但看不到发送的内容。

Superlogical 目前与 Tailscale 达成协议，使用其全球中继集群。这些中继由 Tailscale 拥有和管理，但配对不需要也不使用 Tailscale 账户，不会加入任何 tailnet，Tailscale 也无法读取流经的任何流量。

服务端仅在所有者请求配对设备时启动配对。当配对链接处于打开状态或存在任何已配对设备时，服务端会：

- 在启动时从 `relays.superlogical.com` 获取中继列表，之后约每小时获取一次。每次请求发送你的 IP 地址以及包含 Rex 版本的 User-Agent（例如 `rex/1.0.2`）。
- 与列表中的两个中继保持连接。首次选择中继时，它会测量哪些中继距离最近。
- 在条件允许时通过 UDP 与已配对设备建立直连，并请求你的路由器通过 UPnP、NAT-PMP 或 PCP 打开端口。

与服务端配对或连接已配对服务端的设备也会从其自身一侧通过本地 Rex 服务端执行相同操作。当没有已配对设备且没有打开的配对链接时，服务端不会建立任何此类连接。

### 内置 Tailscale

[内置 Tailscale](../linux/remote-access.md#内置-tailscale)在主动开启前处于关闭状态。开启后，服务端会运行其自身的 Tailscale 设备，该设备会像其他任何设备一样连接至 Tailscale：

- Tailscale 的协调服务器（或你选择的控制服务器），用于登录并加入你的 tailnet。该设备会告知对方自己是 Rex 服务端及版本号。
- Tailscale 的中继服务器，以及你 tailnet 上的其他设备。
- 你的路由器，通过 UPnP、NAT-PMP 或 PCP 打开端口。
- Let's Encrypt，用于获取服务端的 HTTPS 证书。

该 Tailscale 设备还会向 Tailscale 上传其日志与客户端指标，如同 Tailscale 官方应用默认所做的那样。这些是关于连接本身的 Tailscale 日志，而非你的终端内容。如果你的 tailnet 管理员开启了网络流日志，这些日志也会发送至 Tailscale。[Tailscale 隐私政策](https://tailscale.com/privacy-policy)涵盖了此数据。这些数据均不会发送至 Superlogical。

### 机器自带的 Tailscale

在使用 Tailscale Serve 或 tailnet 地址时，Rex 仅通过本地套接字向机器上已安装的 Tailscale 询问当前连接者的身份，自身不会建立任何网络连接。

## 网络端点

以下是 Rex 连接的所有主机。所有连接均为出站连接，且 Rex 在单机使用时不需要其中任何一项。

| 主机 | 端口 | 使用方 | 触发时机 | 关闭方式 |
| --- | --- | --- | --- | --- |
| `blob.superlogical.com` | TCP 443 | Rex Mac 客户端 | [检查更新](#检查更新)，约每天一次 | 无法关闭 |
| `blob.superlogical.com` | TCP 443 | Rex Windows 客户端 | [检查更新](#rex-windows-客户端)，约每天一次 | **Automatically Check for Updates** |
| `blob.superlogical.com` | TCP 443 | Rex Mac 与 Windows 客户端 | 下载更新，或从[服务端通道](#server-versions)下载服务端 | 手动下载更新，并保留内置（Bundled）服务端 |
| `blob.superlogical.com` | TCP 443 | Rex Mac、iOS 与 Windows 客户端 | 打开[发行说明](#release-notes)时 | 不打开发行说明 |
| `blob.superlogical.com` | TCP 443 | 安装脚本、Nix、WinGet | 安装或更新 Rex | 从软件包仓库安装 |
| `pkgs.superlogical.com` | TCP 443 | 包管理器、安装脚本、Nix、WinGet | 安装或更新 Rex | 移除 Rex 的软件源 |
| `pkgs.superlogical.com` | TCP 443 | `rex` CLI | [`rex server install ssh://HOST`](#通过-ssh-安装) | 不运行该命令 |
| `dl.superlogical.com` | TCP 443 | 所有使用 `blob.superlogical.com` 或 `pkgs.superlogical.com` 的组件 | 当上述任一主机将请求重定向至此主机时 | 关闭发起请求的对应功能 |
| `relays.superlogical.com` | TCP 443 | Rex 服务端 | [配对](#配对)开启期间，约每小时一次 | [设备策略](#设备策略) |
| 中继列表中的每个主机 | TCP 443、UDP 3478 | Rex 服务端 | [配对](#配对)开启期间 | [设备策略](#设备策略) |
| 已配对的另一台设备 | UDP，任意端口 | Rex 服务端 | [配对](#配对)开启期间，直连路径可用时 | [设备策略](#设备策略) |
| 你的路由器 | UDP 5351、UDP 1900 | Rex 服务端 | 配对或内置 Tailscale 开启期间 | [设备策略](#设备策略) |
| [Tailscale 的服务器](https://tailscale.com/kb/1082/firewall-ports) | 见 Tailscale 列表 | Rex 服务端、Rex iOS 客户端 | [内置 Tailscale](#内置-tailscale)开启期间 | 未开启时默认关闭 |
| `acme-v02.api.letsencrypt.org` | TCP 443 | Rex 服务端 | 内置 Tailscale 开启期间，用于获取 HTTPS 证书 | 未开启时默认关闭 |
| [Apple 的服务器](https://support.apple.com/en-us/101555) | 见 Apple 列表 | Rex iOS 客户端 | App Store 与 TestFlight 更新，以及[崩溃报告](#崩溃报告与分析数据) | 见 [Rex iOS 客户端](#rex-ios-客户端) |
| 你添加的服务器 | 你指定的端口 | 所有 Rex 应用、`rex` CLI | 当服务器在你的列表中或你在命令中指定它时 | 移除该服务器 |

**请按 DNS 名称放行 Superlogical 的主机。** 这些主机背后的 IP 地址可能会在无通知的情况下变更。`blob.superlogical.com` 和 `pkgs.superlogical.com` 会将大多数请求（包括更新订阅源和下载）重定向到 `dl.superlogical.com`，因此请同时放行这三个域名。

**中继主机列在中继列表中。** Rex 从 [`https://relays.superlogical.com/v1/relays.json`](https://relays.superlogical.com/v1/relays.json) 读取该列表。除非条目中另行指定了 `port` 或 `stun_port`，否则每个条目的 `host` 均为中继服务器，使用 TCP 443 和 UDP 3478 端口。该列表无需发布新版 Rex 即可将中继迁移到其他主机，因此更新防火墙规则时请核对列表。

列表中的中继归 Tailscale 所有，例如 `derp1f.tailscale.com`。Tailscale 会在不通知的情况下重命名或替换这些中继，因此请按域名放行 `*.tailscale.com` 的 TCP 443 和 UDP 3478，不要逐个放行。拦截 `tailscale.com` 的网络会同时拦截配对。

对于内置 Tailscale 和 Apple，请使用表格中链接的各自官方列表。它们会更改列表且不通知我们。

### 设备策略

[设备策略](../../server/device-policy.md)会为机器上的每个 Rex 服务端禁用端点，包括 Rex Mac 客户端和 Rex Windows 客户端内置的服务端：

| 策略键 | 停止连接的端点 |
| --- | --- |
| `allow_tailscale: false` | Tailscale 的服务器、Let's Encrypt，以及用于内置 Tailscale 的路由器。不会停止配对（配对的中继也属于 Tailscale） |
| `allow_pairing: false` | `relays.superlogical.com`、中继列表中的中继主机、已配对的另一台设备，以及用于服务端配对的路由器 |
| `allow_remote_access: false` | 以上全部 |

策略禁用后，运行中的服务端会在约一分钟内停止这些连接。详见[更改策略](../../server/device-policy.md#更改策略)。

**策略不会停止表格中的其余连接。** 检查更新、发行说明、包管理器、你添加的服务器以及 Rex iOS 客户端仍按原有方式运行。
