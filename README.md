# DeepSeek Harness Desktop 官方下载地址列表

> 只收录 DeepSeek 官方原版（`download.deepseek.com`），不收社区版。
> 主站：https://dsh.olandev.com/ ｜ GitHub 镜像：https://github.com/olansoft/dsh-desktop-downloads
> 最后核查：2027-01-01。共 60 个发行版，其中 28 个有桌面安装包；最新有包版本 0.4.1-alpha.2。
> 表中链接均为核查时实测 HTTP 200 的直链；新发行版会自动核实后追加。

## 拼接规则

```
https://download.deepseek.com/dsh-desk/bin/<arch>/[stable/]deepseek-harness-<version>-<arch>.<ext>
```

- `mac-arm64`：macOS Apple Silicon，`dmg` 手动安装 / `zip` 自动更新包
- `mac-x64`：macOS Intel，`dmg` / `zip`，仅早期版本（0.2.1 线停更），从无 `stable/` 路径
- `win-x64`：Windows x64，只有 `exe`
- `stable/` 子目录 0.2.2-rc.5 起出现；拼新版本时带与不带两个候选都探，200 的为准。双份并存时表中链接指向 `stable/` 那份。
- 版本号原样填：`0.3.0-rc.3`（带点），早期测试版带日期后缀如 `0.1.7-rc.1.20260924.1`。

更新清单（feeds）：

- macOS Apple Silicon：https://download.deepseek.com/dsh-desk/feeds/mac-arm64/stable-mac.yml
- macOS Intel：https://download.deepseek.com/dsh-desk/feeds/mac-x64/nightly-mac.yml
- Windows：https://download.deepseek.com/dsh-desk/feeds/win-x64/stable.yml

latest 别名（官网下载按钮，指向当前版）：

- https://download.deepseek.com/desktop/dsh-latest-macos-arm64.dmg
- https://download.deepseek.com/desktop/dsh-latest-macos-x64.dmg
- https://download.deepseek.com/desktop/dsh-latest-windows-x64.exe

## 版本列表（新 → 旧）

| 版本 | 包日期 | macOS arm64 | macOS x64 | Windows x64 | 说明 |
|---|---|---|---|---|---|
| 0.4.1-alpha.2 | 2027-01-01 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.1-alpha.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.1-alpha.2-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.4.1-alpha.2-win-x64.exe) | 仅不带 stable/ |
| 0.4.1-alpha.1 | 2026-12-29 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.1-alpha.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.1-alpha.1-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.4.1-alpha.1-win-x64.exe) | 仅不带 stable/ |
| 0.4.0-rc.2 | 2026-12-29 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.4.0-rc.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.4.0-rc.2-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.4.0-rc.2-win-x64.exe) | 仅 stable/ |
| 0.4.0-rc.1 | 2026-12-26 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.4.0-rc.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.4.0-rc.1-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.4.0-rc.1-win-x64.exe) | stable/ 与不带双份 |
| 0.4.0-alpha.3 |  | — | — | — | 无桌面包 |
| 0.4.0-alpha.2 | 2026-12-26 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.0-alpha.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.0-alpha.2-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.4.0-alpha.2-win-x64.exe) | 仅不带 stable/ |
| 0.4.0-alpha.1 | 2026-12-23 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.0-alpha.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.4.0-alpha.1-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.4.0-alpha.1-win-x64.exe) | 仅不带 stable/ |
| 0.3.0-rc.5 | 2026-12-23 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.5-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.5-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.3.0-rc.5-win-x64.exe) | stable/ 与不带双份 |
| 0.3.0-rc.4 | 2026-12-17 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.4-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.4-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.3.0-rc.4-win-x64.exe) | 仅 stable/ |
| 0.3.0-rc.3 | 2026-12-16 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.3-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.3-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.3.0-rc.3-win-x64.exe) | 仅 stable/ |
| 0.3.0-rc.2 | 2026-12-14 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.2-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.3.0-rc.2-win-x64.exe) | 仅 stable/ |
| 0.3.0-rc.1 | 2026-12-12 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.3.0-rc.1-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.3.0-rc.1-win-x64.exe) | 仅 stable/ |
| 0.3.0-alpha.1 |  | — | — | — | 无桌面包 |
| 0.2.3-alpha.4 |  | — | — | — | 无桌面包 |
| 0.2.3-alpha.3 | 2026-11-28 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.3-alpha.3-mac-arm64.dmg) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.3-alpha.3-win-x64.exe) | 仅不带 stable/ |
| 0.2.3-alpha.2 | 2026-11-23 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.3-alpha.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.3-alpha.2-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.3-alpha.2-win-x64.exe) | 仅不带 stable/ |
| 0.2.3-alpha.1 |  | — | — | — | 无桌面包 |
| 0.2.2-rc.5 | 2026-11-18 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.2.2-rc.5-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/stable/deepseek-harness-0.2.2-rc.5-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/stable/deepseek-harness-0.2.2-rc.5-win-x64.exe) | stable/ 与不带双份 |
| 0.2.2-rc.4 |  | — | — | — | 无桌面包 |
| 0.2.2-rc.3 | 2026-11-13 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.2-rc.3-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.2-rc.3-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.2-rc.3-win-x64.exe) | 仅不带 stable/ |
| 0.2.2-rc.2 | 2026-11-11 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.2-rc.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.2-rc.2-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.2-rc.2-win-x64.exe) | 仅不带 stable/ |
| 0.2.2-rc.1 | 2026-11-04 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.2-rc.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.2-rc.1-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.2-rc.1-win-x64.exe) | 仅不带 stable/ |
| 0.2.2-alpha.3 | 2026-11-03 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.2-alpha.3-mac-arm64.dmg) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.2-alpha.3-win-x64.exe) | 仅不带 stable/ |
| 0.2.2-alpha.2 |  | — | — | — | 无桌面包 |
| 0.2.1-rc.5 | 2026-10-30 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.5-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.5-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.1-rc.5-win-x64.exe) | 仅不带 stable/ |
| 0.2.1-rc.4 | 2026-10-27 | — | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.1-rc.4-mac-x64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.1-rc.4-mac-x64.zip) | — | 仅不带 stable/ |
| 0.2.1-rc.3 | 2026-10-24 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.3-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.3-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.1-rc.3-win-x64.exe) | 仅不带 stable/ |
| 0.2.1-rc.2 | 2026-10-17 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.2-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.1-rc.2-win-x64.exe) | 仅不带 stable/ |
| 0.2.1-rc.1 | 2026-10-17 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.1-rc.1-mac-arm64.zip) | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.1-rc.1-mac-x64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.1-rc.1-mac-x64.zip) | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.1-rc.1-win-x64.exe) | 仅不带 stable/ |
| 0.2.1-alpha.5 |  | — | — | — | 无桌面包 |
| 0.2.1-alpha.4 |  | — | — | — | 无桌面包 |
| 0.2.1-alpha.3 |  | — | — | — | 无桌面包 |
| 0.2.1-alpha.2 |  | — | — | — | 无桌面包 |
| 0.2.1-alpha.1 |  | — | — | — | 无桌面包 |
| 0.2.0-rc.2 | 2026-09-29 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.0-rc.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.0-rc.2-mac-arm64.zip) | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.0-rc.2-mac-x64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.0-rc.2-mac-x64.zip) | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.0-rc.2-win-x64.exe) | 仅不带 stable/ |
| 0.2.0-rc.1 | 2026-09-28 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.0-rc.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.2.0-rc.1-mac-arm64.zip) | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.0-rc.1-mac-x64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.2.0-rc.1-mac-x64.zip) | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.2.0-rc.1-win-x64.exe) | 仅不带 stable/ |
| 0.1.7-rc.2 | 2026-09-24 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.1.7-rc.2-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.1.7-rc.2-mac-arm64.zip) | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.1.7-rc.2-mac-x64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-x64/deepseek-harness-0.1.7-rc.2-mac-x64.zip) | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.1.7-rc.2-win-x64.exe) | 仅不带 stable/ |
| 0.1.7-rc.1.20260924.1 | 2026-09-24 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.1.7-rc.1.20260924.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.1.7-rc.1.20260924.1-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.1.7-rc.1.20260924.1-win-x64.exe) | 仅不带 stable/；带日期后缀的测试版 |
| 0.1.7-rc.1 | 2026-09-24 | [dmg](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.1.7-rc.1-mac-arm64.dmg) · [zip](https://download.deepseek.com/dsh-desk/bin/mac-arm64/deepseek-harness-0.1.7-rc.1-mac-arm64.zip) | — | [exe](https://download.deepseek.com/dsh-desk/bin/win-x64/deepseek-harness-0.1.7-rc.1-win-x64.exe) | 仅不带 stable/ |
| 0.1.7-alpha.2 |  | — | — | — | 无桌面包 |
| 0.1.7-alpha.1 |  | — | — | — | 无桌面包 |
| 0.1.6-alpha.2 |  | — | — | — | 无桌面包 |
| 0.1.6-alpha.1 |  | — | — | — | 无桌面包 |
| 0.1.5-rc.3 |  | — | — | — | 无桌面包 |
| 0.1.5-rc.2 |  | — | — | — | 无桌面包 |
| 0.1.5-rc.1 |  | — | — | — | 无桌面包 |
| 0.1.5-alpha.2 |  | — | — | — | 无桌面包 |
| 0.1.5-alpha.1 |  | — | — | — | 无桌面包 |
| 0.1.3-alpha.2 |  | — | — | — | 无桌面包 |
| 0.1.3-alpha.1 |  | — | — | — | 无桌面包 |
| 0.1.2-rc.1 |  | — | — | — | 无桌面包 |
| 0.1.2-alpha.5 |  | — | — | — | 无桌面包 |
| 0.1.2-alpha.4 |  | — | — | — | 无桌面包 |
| 0.1.2-alpha.3 |  | — | — | — | 无桌面包 |
| 0.1.2-alpha.2 |  | — | — | — | 无桌面包 |
| 0.1.2-alpha.1 |  | — | — | — | 无桌面包 |
| 0.1.1-rc.2 |  | — | — | — | 无桌面包 |
| 0.1.1-rc.1 |  | — | — | — | 无桌面包 |
| 0.1.0-rc.8 |  | — | — | — | 无桌面包 |
| 0.1.0-rc.7 |  | — | — | — | 无桌面包 |
