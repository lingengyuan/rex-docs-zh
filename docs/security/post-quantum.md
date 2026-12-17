> 原文：https://www.superlogical.com/rex/docs/security/post-quantum
> 原文版本：19495074e278（抓取于 2026-12-17）

# 后量子密码（PQC）

2026 年 12 月，NSA、CISA 和国家网络总监办公室针对近期影响现有部分密码学的技术进展发布了[联合声明](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)，NSA 也发布了[安全建议](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)，敦促加快向后量子密码迁移。

随后，多家支撑互联网基础设施的公司也纷纷发表声明。[Amazon、Anthropic、Apple、Google、OpenAI 等公司](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)联合发布声明支持美国政府的指导意见。Google 将其自身的后量子迁移期限提前至 [2029 年](https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/)，[Cloudflare](https://blog.cloudflare.com/post-quantum-roadmap/) 也以同年为目标。

这引发了关于各系统软件中后量子密码支持现状的诸多讨论。Superlogical 和 Rex 处于关键的安全位置，因此我们致力于支持这一过渡。

本页说明 Rex 已经在哪些地方使用了后量子密码、哪些地方尚未支持，以及你如何应对这些空白。内容涵盖 Rex 建立的各类连接、Rex 软件包与应用的签名、如何自行核对 Rex 的签名密钥，以及其余部分的路线图。

## 连接

| 连接 | 密钥交换 | 是否支持后量子 |
| --- | --- | --- |
| Rex 的 TLS 连接 | X25519MLKEM768 | 是 |
| Superlogical 的域名 | X25519MLKEM768 | 是 |
| 配对的 DERP 中继 | X25519MLKEM768 | 是 |
| 内置 Tailscale（设备之间） | 带 ML-KEM-768 的 WireGuard | 是（当对端支持时） |
| 内置 Tailscale（至 Tailscale 服务器） | X25519 | 否 |
| 配对隧道 | 带预共享密钥的 WireGuard | 是 |
| `ssh://` 远程主机 | 取决于系统 `ssh` 的选择 | 取决于你的 `ssh` |
| Rex iOS 客户端的 SSH 客户端 | 仅经典算法 | 否 |

尚未就绪的连接均受限于上游组件：

- 内置 Tailscale 与 Tailscale 自身协调服务器的连接使用 X25519。协调服务器负责登录你的设备并告知对端信息，但你的终端流量绝不经过它。经过 Tailscale 中继服务器的流量仍受设备间 WireGuard 握手的保护。
- Rex iOS 客户端的 SSH 客户端仅提供经典密钥交换，因为它所基于的 `swift-nio-ssh` 库尚未实现后量子密钥交换。详见 [Rex iOS 客户端](#rex-ios-客户端)。

`ssh://` 远程主机取决于你机器上的 `ssh`。详见 [SSH](#ssh)。

### TLS 加密

Rex 服务端的 HTTPS 监听器、客户端与服务端的 WebSocket 连接、通过 tailnet 的连接以及[登录服务端](../linux/login-server.md)均使用 TLS。Rex 使用 Go 构建，默认提供混合密钥交换 X25519MLKEM768。

`pkgs.superlogical.com`、`blob.superlogical.com`、`dl.superlogical.com` 和 `relays.superlogical.com` 同样会与支持该算法的客户端协商 X25519MLKEM768。配对的中继同样如此，它们就是 Tailscale 的中继服务器。

### 内置 Tailscale

[内置 Tailscale](../linux/remote-access.md#内置-tailscale) 会与支持该功能的其他设备使用混合 ML-KEM-768 WireGuard 握手。较旧的 Tailscale 设备会回退到经典握手。

## SSH

`ssh://` 远程主机通过子进程运行你系统的 `ssh` 并使用你的个人配置，因此其后量子就绪程度取决于你的配置。OpenSSH 10.0 及更高版本在连接支持的服务器时，默认使用后量子算法 `mlkem768x25519-sha256`。以下记录了两个重要例外情况。

若要查看某台主机使用的方法，请运行：

```sh
ssh -v build.example.com true 2>&1 | grep 'kex: algorithm'
```

### macOS

**在 macOS 上，`ssh://` 远程主机可能不会使用后量子密钥交换。** Apple 的 `ssh` 会读取 `/etc/ssh/crypto.conf`，该文件将经典算法 `ecdh-sha2-nistp256` 排在第一位。由于每台服务器都支持它，即使服务器支持后量子方法，macOS 也会优先选择它。

请运行上述检查命令查看你的主机使用了哪种方法。如果你需要从 Mac 发起后量子 SSH 连接，请在修改配置前先了解你所用的 macOS 版本如何配置 `ssh`，或咨询管理你 Mac 的人员。

该行为已在 macOS 27.2.1 上验证。

### Windows

在 Windows 上，`ssh://` 远程主机不使用后量子密钥交换。Windows 内置的 OpenSSH 版本为 9.5，不包含 ML-KEM 或任何其他后量子方法。

请运行上述检查命令查看你的主机使用了哪种方法。如果你需要从 Windows 发起后量子 SSH 连接，请在修改前先查找适用于你 Windows 版本的较新 OpenSSH，或咨询管理你 PC 的人员。

该行为已在 Windows 11 26H2（build 26300.10248）上验证。

### Rex iOS 客户端

Rex iOS 客户端拥有自己的 SSH 客户端，目前尚不支持后量子密钥交换，正在等待其所基于的 SSH 库支持。详见[路线图](#路线图)。

## 签名

目前 Rex 应用的签名均为经典算法。

Rex 支持的包管理器均尚不支持验证第三方软件源的后量子签名，因此 Rex 自身的软件包密钥采用 RSA-4096。它们未使用 2026 年 12 月安全建议中提及的 256 位椭圆曲线。

| 签名对象 | 签名方式 | 密钥 |
| --- | --- | --- |
| apt、rpm 和 pacman 软件包 | OpenPGP | RSA-4096 |
| Alpine 软件包与 FreeBSD 软件目录 | apk 和 pkg 各自的 RSA 签名（基于 SHA-256） | RSA-4096 |
| Rex Windows 客户端 | Authenticode，通过 Azure Artifact Signing | Microsoft 密钥 |
| Rex Mac 客户端与 macOS 服务端二进制文件 | Developer ID 与公证（notarization） | Apple 密钥 |
| Rex Mac 客户端更新 | Sparkle 的 Ed25519 签名，配合代码签名检查 | Ed25519 |

当 Microsoft、Apple 和 Sparkle 支持后量子签名后，最后三项将随之迁移。

## 验证密钥

你可以将系统信任的 Rex 密钥与下方指纹核对。Rex 的软件包会在这些位置保持密钥更新，详见[软件包内容](../linux/installation.md#软件包内容)。

| 软件包 | 密钥保存位置 |
| --- | --- |
| apt | `/usr/share/keyrings/rex-archive-keyring.gpg`，来自 `rex-archive-keyring` |
| dnf、yum 和 zypper | rpm 的密钥环，来自 `https://pkgs.superlogical.com/rex/keys/rex.asc` |
| pacman | pacman 的密钥环，来自 `rex-keyring` |
| Alpine | `/etc/apk/keys/hello@superlogical.com-33cd23a8.rsa.pub`，来自 `rex-keys` |
| FreeBSD | `/usr/local/etc/pkg/fingerprints/rex/trusted/hello@superlogical.com-33cd23a8`，来自 `rex` |

### OpenPGP 密钥

apt、rpm 和 pacman 使用同一个 OpenPGP 密钥。其主密钥仅用于签发签名子密钥，不会存放在构建 Rex 的机器上；由子密钥负责签署软件包。

| 密钥 | 指纹 |
| --- | --- |
| 主密钥 | `E28636AC71905C6DDE40C1EDFAA6B80F641307A7` |
| 签名子密钥 | `E032B88AE0C279B9EA9BDF27C00363666EE29BCE` |

在 Debian 和 Ubuntu 上：

```sh
gpg --show-keys /usr/share/keyrings/rex-archive-keyring.gpg
```

在 Arch 上：

```sh
sudo pacman-key --finger E28636AC71905C6DDE40C1EDFAA6B80F641307A7
```

对于 rpm，或在安装任何软件之前检查密钥：

```sh
curl -fsSL https://pkgs.superlogical.com/rex/keys/rex.asc | gpg --show-keys
```

每条命令都应显示上述两个指纹，且两个密钥均为 `rsa4096`。

### Alpine 与 FreeBSD

Alpine 和 FreeBSD 使用同一个 RSA-4096 密钥。FreeBSD 通过密钥文件的 SHA-256 信任该密钥：

```
6dfabd3946c5385afc3bb49bf983c88ab5a9149fdbeb8a5e9d3c950ec01bdfec
```

在 Alpine 上：

```sh
sha256sum /etc/apk/keys/hello@superlogical.com-33cd23a8.rsa.pub
```

在 FreeBSD 上，`fingerprint` 行应与之匹配：

```sh
cat /usr/local/etc/pkg/fingerprints/rex/trusted/hello@superlogical.com-33cd23a8
```

## 路线图

截至 2026 年 12 月，各部分的进展如下。每当某项有新进展时，我们会更新本表。

| 项目 | 说明 | 状态 |
| --- | --- | --- |
| [TLS](#tls-加密) | 为 Rex 建立的每条 TLS 连接提供后量子密钥交换。 | 已完成 |
| [内置 Tailscale](#内置-tailscale) | Tailscale 设备之间的后量子 WireGuard。 | 已完成 |
| [配对](privacy.md#配对) | 在每条配对隧道的握手中使用预共享密钥。 | 已完成 |
| [SHA-256 Alpine 签名](#签名) | 使用 SHA-256 替代 SHA-1 签署 Alpine 软件包。 | 已完成 |
| [密钥更新软件包](../linux/upgrading.md#签名密钥) | 在系统上保持 Rex 签名密钥为最新的软件包，使更换新密钥时无需重新运行安装脚本。 | 已完成 |
| 后量子签名密钥 | 与 RSA 密钥一同安装的后量子签名密钥。 | 计划中 |
| 后量子 rpm 签名 | 同时使用新密钥签署 rpm 软件包。 | 计划中，待密钥广泛安装后推进 |
| 其他后量子软件包签名 | 使用新密钥签署 apt、pacman、Alpine 和 FreeBSD 软件包。 | 等待各包管理器支持 |
| [Rex iOS 客户端的后量子 SSH](#rex-ios-客户端) | 在 Rex iOS 客户端的 SSH 客户端中支持后量子密钥交换。 | 等待 swift-nio-ssh 支持 |
| 后量子代码签名 | 为 Rex Windows 客户端和 Rex Mac 客户端提供后量子签名。 | 等待 Microsoft 和 Apple 支持 |
