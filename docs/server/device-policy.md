> 原文：https://www.superlogical.com/rex/docs/server/device-policy
> 原文版本：c2402edbe054（抓取于 2027-01-01）

# 设备策略

设备策略允许管理员在受管的机器上禁用 Rex 的部分功能，例如 Tailscale、所有网络访问等。管理员可通过配置文件、macOS 配置描述文件或 Windows 注册表设置策略。

如果 Rex 拒绝了某项操作并将你引导至此，请参阅[错误与警告](#错误与警告)。只有机器的管理员才能更改其策略。

## 快速入门

本节配置一个示例（但真实可用）的策略，仅允许在单台机器上本地使用。

这会强制 Rex 仅通过 Unix 套接字或 Windows 命名管道监听；如需对外暴露到互联网，则由管理员自行采用其他方式（如代理）实现。这是一个很好的示例，展示如何锁定 Rex 使其仅按你期望的方式监听。

1. 将[下方策略](#策略格式)保存为 `device-policy.jsonc`，并将 `managed_by` 改为你的组织名称。当触发策略限制时，Rex 会向用户显示该名称。

2. 以管理员身份将文件复制到指定位置。在 macOS 上：

   ```sh
   sudo mkdir -p "/Library/Application Support/rex"
   sudo install -m 0644 device-policy.jsonc "/Library/Application Support/rex/"
   ```

   在 Linux 上：

   ```sh
   sudo mkdir -p /etc/rex
   sudo install -m 0644 device-policy.jsonc /etc/rex/
   ```

   FreeBSD 和 Windows 的路径见[策略位置](#策略位置)。

3. 检查 Rex 是否已读取该策略：

   ```sh
   rex server device-policy
   ```

   每项功能应显示 `locked`，该文件的存储位置应显示 `valid`。详见[查看策略](#查看策略)。

4. 等待所有正在运行的 Rex 服务端约一分钟，使其关闭策略禁用的监听器。详见[更改策略](#更改策略)。

若要将同一策略下发到多台机器，请参阅 [macOS](#macos)、[Windows](#windows) 和 [NixOS](#nixos-系统)。

## 策略格式

策略采用 JSON 格式，允许使用注释和尾随逗号，以便在策略中直接说明各项设置。以下示例策略仅允许本地使用：

```jsonc
{
  "version": 1,
  // 当禁用某项功能时，Rex 会向用户显示此名称。
  "managed_by": "Example Corp",
  // 禁用 Tailscale、明文 TCP 监听器和配对，
  // 以及后续 Rex 版本新增的任何远程功能。
  "allow_remote_access": false,
  // 不允许任何浏览器页面向 Rex 打开 WebSocket。
  "websocket_origins": []
  // 若要阻止旧版本运行，可添加允许的最早 Rex 版本：
  //   "minimum_version": "1.1.0",
  // 早于该版本的 Rex，或没有版本号的构建版本，将禁用所有远程功能。
}
```

所有键都位于对象的顶层：

| 键 | 作用 |
| --- | --- |
| `version` | 必须为 `1`。 |
| `managed_by` | 你的组织名称。Rex 会在每次拒绝操作时显示该名称。 |
| `allow_remote_access` | 设为 `false` 时，禁用 Tailscale、明文 TCP 监听器和配对，以及后续 Rex 版本新增的任何远程功能。 |
| `allow_tailscale` | 设为 `false` 时，禁用[内置 Tailscale](../preview/linux/remote-access.md#内置-tailscale)，以及 `tailnet://` 和 `tailnet-serve://` 监听器。它不会停止[配对](../preview/security/privacy.md#配对)，即使配对的中继也使用 Tailscale。 |
| `allow_anonymous` | 设为 `false` 时，禁用所有[明文 TCP 监听器](../preview/linux/remote-access.md#明文-http)以及 `--allow-anonymous` 本身。 |
| `allow_pairing` | 设为 `false` 时，禁止将其他设备与 Rex 配对，也禁止将此机器与另一台 Rex 服务端配对。 |
| `websocket_origins` | 服务端通过 `--websocket-origin-pattern` 所能允许的来源模式列表。空列表表示全部禁止。 |
| `minimum_version` | 允许启用远程功能的最早 Rex 版本，例如 `"1.1.0"`。更早的版本或开发构建版本将禁用所有远程功能。 |

将 `allow_` 键设为 `true` 与省略该键效果相同。它无法重新开启其他位置禁用的功能；如果多个查找路径中都存在策略，Rex 会合并所有策略并取最严格的并集。

若只需禁用部分功能，可省略 `allow_remote_access`，仅设置需要禁用的功能键。以下策略禁用了 Tailscale 和配对，但仍允许在 VPN 上使用明文 HTTP 监听器：

```jsonc
{
  "version": 1,
  "managed_by": "Example Corp",
  "allow_tailscale": false,
  "allow_pairing": false,
}
```

`websocket_origins` 会将传入服务端的每个来源模式与列表中的文本逐字比较（忽略大小写）。例如 `*.example.com` 只有在列表中本身包含 `*.example.com` 时才被允许；如果列表中只有能匹配相同站点的其他模式，则不会被允许。

Rex 会忽略不认识的键，并在 `rex server device-policy` 中为其显示警告。因此为新版 Rex 编写的策略仍可应用于旧版 Rex。但如果已知键的值类型错误，则情况不同：Rex 无法判断你的意图，会将该策略视为无效。详见[策略位置](#策略位置)。

## 策略位置

| 系统 | 位置 |
| --- | --- |
| macOS | `/Library/Application Support/rex/device-policy.jsonc` |
| macOS | 在域 `com.superlogical.rex` 中设置 `RexDevicePolicy` 的[配置描述文件](#macos) |
| Linux | `/etc/rex/device-policy.jsonc` |
| FreeBSD | `/usr/local/etc/rex/device-policy.jsonc` |
| Windows | `C:\Program Files\Rex\device-policy.jsonc` |
| Windows | `HKLM\SOFTWARE\Policies\Superlogical\Rex` 下的[注册表值](#windows) `RexDevicePolicy` |

每个位置保存的文本格式相同，均为带注释的 JSON 文本。

**只有管理员才能写入策略。** 如果其他用户也能写入该文件，Rex 会拒绝读取，并出于安全考虑禁用所有远程功能：

- 在 macOS、Linux 和 FreeBSD 上，文件及其所在目录必须归 root 所有，且同组用户和其他用户均不可写入。文件不能是符号链接。
- 在 Windows 上，文件及其所在文件夹必须归 Administrators、SYSTEM 或 TrustedInstaller 所有，且其他账户均不可写入。复制到 `C:\Program Files` 中的文件默认即具有正确的权限。注册表键遵循相同的规则。

在 Mac 上，Rex 仅读取配置描述文件中的强制值，绝不读取通过 `defaults write` 设置的值；在 Windows 上，绝不读取 `HKEY_CURRENT_USER` 下的注册表键，因为普通用户均可写入这两处。任何命令行标志、环境变量或设置都无法让 Rex 改用其他策略或关闭策略。

当多个位置存在策略时，Rex 对每个键都采用最严格的值。

**无效策略或权限不当（可被普通用户写入）的策略会强制禁用所有功能。** 出于安全考虑，一旦发生配置错误或篡改，Rex 无法确认真实意图，因此会禁用所有受策略控制的功能。

## macOS

在 Mac 上，你可以通过移动设备管理（MDM）服务下发配置描述文件来代替配置文件。该描述文件在偏好设置域 `com.superlogical.rex` 中设置键 `RexDevicePolicy`。

**该值必须是单个字符串，包含完整的策略文本**，而不是键值对字典。在通过表单填写键值的 MDM 服务中，请在域 `com.superlogical.rex` 下添加类型为 String 的键 `RexDevicePolicy`，并将完整策略粘贴为其值。

请为整台 Mac 下发描述文件。仅针对单个用户的描述文件不适用于以其他用户身份运行的 Rex。

## Windows

在 Windows 上，你可以使用任何修改注册表的工具，将策略写入 `HKLM\SOFTWARE\Policies\Superlogical\Rex` 下的注册表值 `RexDevicePolicy` 来代替文件。其值为完整的策略文本，类型可为 `REG_SZ`，或每行一个字符串的 `REG_MULTI_SZ`。

**在 `REG_MULTI_SZ` 中不要留空行。** 该类型的值会在第一个空字符串处截断，因此 Rex 只会读取空行之前的内容。

## NixOS 系统

在 NixOS 上，请使用 `programs.rex.devicePolicy` 设置策略，不要手动编写文件。每个属性对应策略中的一个键，模块会自动添加 `version = 1`：

```nix
{
  imports = [ rex.nixosModules.rex ];

  programs.rex.devicePolicy = {
    managed_by = "Example Corp";
    allow_remote_access = false;
    websocket_origins = [ ];
  };
}
```

该模块会生成 `/etc/rex/device-policy.jsonc`。此选项位于 `programs.rex` 下，无需开启 `services.rex.enable` 即可生效，因为设备策略覆盖机器上的所有 Rex 实例，而不仅仅是共享服务端。

**不要使用 `environment.etc` 写入该文件。** 默认情况下，它会创建一个指向 Nix store 的符号链接；而 Rex 会拒绝符号链接形式的策略文件，并禁用所有远程功能。`programs.rex.devicePolicy` 选项会写入归 root 所有的真实文件。详见 [NixOS 模块](../preview/linux/installation.md#nixos-模块)。

## 查看策略

`rex server device-policy` 会读取当前机器上的策略并说明哪些功能已被禁用。它不需要运行中的服务端，也不需要管理员权限：

```sh
rex server device-policy
```

在注册表中配置了上述策略的 Windows PC 上，该命令会输出：

```
policy: managed by Example Corp
remote access: locked: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
tailscale: locked: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
anonymous listeners: locked: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
pairing: locked: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
network plugins: locked: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
websocket origins: none: websocket_origins limits browser origins in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
store: file C:\Program Files\Rex\device-policy.jsonc: absent
store: registry HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy: valid
```

每项功能会显示 `allowed`，或者显示 `locked` 并附上禁用它的键及策略位置。每行 `store` 代表 Rex 查找的一个位置及其状态：

| 状态 | 含义 |
| --- | --- |
| `absent` | 此处无策略 |
| `valid` | Rex 正在应用的有效策略 |
| `untrusted` | Rex 无法读取或信任的策略，并附带原因。此时所有远程功能均已禁用。 |

在 Mac 上，配置描述文件也是一个存储位置。当 Rex 能识别描述文件的作用范围时，该行末尾会显示 `(whole Mac)` 或 `(this user only)`。未配置策略的机器会输出：

```
policy: none
remote access: allowed
tailscale: allowed
anonymous listeners: allowed
pairing: allowed
network plugins: allowed
websocket origins: any
store: file /Library/Application Support/rex/device-policy.jsonc: absent
store: profile com.superlogical.rex:RexDevicePolicy: absent
```

如果任何存储位置为 `untrusted`，该命令会以状态码 1 退出，否则以 0 退出，便于安装脚本检查配置结果。传入 `--json` 会以 JSON 格式输出相同信息，包含每个存储位置中保存的策略内容。

该命令读取的是当前的策略状态。已经在运行的服务端可能需要约一分钟来应用更改。详见[更改策略](#更改策略)。

## 错误与警告

当策略禁用了用户请求的操作时，Rex 会说明被禁用的功能、原因以及策略的管理者。例如开启 Tailscale 时会输出：

```
Error: Tailscale is turned off by the device policy that Example Corp manages on this machine: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy.
Only an administrator of this machine can change its device policy, so ask whoever manages it. To see the policy, run 'rex server device-policy' on this machine.
```

如果服务端启动时传入了被策略禁用的选项，服务端仍会启动，但会忽略这些选项，且 `rex server start` 会为每项被跳过的选项打印警告：

```
Rex server running at npipe:////./pipe/rex-S-1-5-21-252691359-3695394007-362392139-1000 (pid 11344)
warning: the device policy turned off --allow-anonymous: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
warning: the device policy turned off --extra-listen http://127.0.0.1:7297: allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy
```

在后台启动的服务端（例如系统服务）会将相同的行写入日志。详见[日志](../preview/windows/running.md#日志)和[共享服务端日志](../preview/linux/shared-server.md#日志)。

唯一会导致服务端无法启动的情况是：策略禁用了明文 TCP 监听器，而 `--listen` 又指定了 TCP 地址，此时服务端将没有任何可用的监听地址。报错会提示改为监听 Unix 套接字或命名管道。

**除管理员外，任何人都无法更改策略。** 如果你需要使用被禁用的功能，请联系机器管理员。运行 `rex server device-policy` 可查看当前策略内容。

## 更改策略

Rex 每次检查策略时都会重新读取，不做缓存，因此能立即感知更改。运行中的服务端如何响应更改取决于具体功能：

| 更改内容 | 生效时机 |
| --- | --- |
| 策略允许开启 Tailscale 或配对 | 立即生效。服务端会在每次请求时检查策略。 |
| 正在运行的 Tailscale 节点或配对 | 约一分钟内生效。服务端每分钟检查一次并将其停止。 |
| 监听器 | 约一分钟内生效。服务端每分钟检查一次并将其关闭。 |
| 启动时的 `--tailscale` | 下次启动服务端时生效 |
| `websocket_origins` | 约一分钟内生效。服务端会断开列表不再允许的页面。 |

**运行中的服务端会关闭策略禁用的监听器**，并终止通过这些监听器的所有连接。如果主监听器（`--listen` 指定的监听器）被禁用，服务端会停止。即使策略之后重新允许该监听器，已关闭的监听器也不会自动恢复，直到服务端重启。[登录服务端](../preview/linux/login-server.md)也会以同样的方式关闭其监听器。

当策略禁用正在运行的 Tailscale 节点时，该节点会以与 `rex server tailscale off` 相同的方式停止。它会保留登录状态，但通过它的所有连接都会中断。服务端日志会记录原因：

```
2026/12/07 15:17:05 WARN  the device policy turned off something that was running command="rex server run" item=Tailscale setting=allow_tailscale reason="allow_remote_access is false in the device policy at HKLM\SOFTWARE\Policies\Superlogical\Rex\RexDevicePolicy" managed_by="Example Corp"
```

**即使策略之后重新允许 Tailscale，它仍会保持关闭状态**，直到有人通过 `rex server tailscale on` 重新开启，或服务端携带 `--tailscale` 重启。配对则会自动恢复：已配对设备仍保留在列表中，在策略重新允许配对后的约两分钟内，服务端会重新为它们提供服务。
