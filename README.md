# Kindle DX MessageBoard

**简体中文** | [English](README_EN.md)

[![Version](https://img.shields.io/badge/version-v1.0.2-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%2011%20x64-lightgrey.svg)](#适用范围)

![Kindle-DX-MessageBoard 效果示意图](assets/preview.svg)

将 **Kindle DX Graphite（B009 / 2.5.8）** 变成桌面休眠封面留言板 / 待办事项板：在 Windows 桌面编辑与预览文字排版，通过 USB 网络直连发送到 Kindle，拔线后文字常驻墨水屏休眠封面。

> 本仓库是从原综合仓库独立拆分出的 **DX 留言板项目**。如需其他功能，请前往对应独立仓库：
> - **Kindle DX 独立扩展屏**：[Kindle-DX-Monitor](https://github.com/hanzhongyuan/Kindle-DX-Monitor)
> - **Kindle Paperwhite 2 休眠封面留言板与 Wi-Fi 离线待办**：[Kindle-PW2-MessageBoard-Todo](https://github.com/hanzhongyuan/Kindle-PW2-MessageBoard-Todo)

## 功能特点

- **可调排版与实时预览**：支持 **1–30 行**、本机已安装字体、**12–120 px** 正文字号，以及 **纵向（824×1200） / 横向（1200×824）** 布局；默认开启“自动缩小字号”。
- **多行草稿自动保存**：支持 `Ctrl+A / Ctrl+C / Ctrl+V` 整段粘贴，草稿保存在 `runtime/messageboard-draft.txt`，排版保存在 `runtime/messageboard-layout.json`（兼容读取旧版 JSON 草稿）。
- **无损可逆机制**：通过带归属标记的临时 bind mount 接管休眠目录，不修改固件、不破坏原始屏保；随时可点击 **“恢复原休眠封面”** 撤销。
- **轻量零额外驱动**：不需要安装虚拟显示驱动、TightVNC、PowerShell 7 或 Kindle VNC 客户端。

## 第一次使用

1. 点击本页 **Code → Download ZIP** 并“全部提取”（请使用完整目录，不要只复制单个 EXE）。
2. 按 [DX 新手上手指南](docs/BEGINNER_GUIDE.zh-CN.md) 完成 DX 越狱、USBNetwork、Python 环境及可信主机公钥配置。

## 日常操作

1. 唤醒 Kindle DX，接上 USB 数据线，保持 USB 网络模式。
2. 双击 **`KindleMessageBoard.exe`**，直接进入留言编辑窗口。
3. 选择行数、字体、字号和纵横方向，在编辑框内一行一条填写内容。
4. 点击 **“预览”** 确认效果，再点 **“发送到 Kindle”**，等待完成提示。
5. 发送完成后可关闭程序并拔掉 USB，文字常驻在休眠封面；如需还原，点击 **“恢复原休眠封面”**。

> 注意：普通休眠和拔线均可保留留言；**Kindle 完整重启后会恢复原封面**，重新发送一次即可。

## 更新时保留本机内容

关闭程序，先备份旧目录，再将新版文件覆盖到原目录，保留 `runtime/` 目录中的本机记录：

| 本机文件 | 内容 |
| --- | --- |
| `runtime/messageboard-draft.txt` | 上次编辑的留言草稿 |
| `runtime/messageboard-layout.json` | 行数、字体、字号、方向与自动缩小设置 |
| `runtime/messageboard-state.json` | 本程序管理 Kindle 留言图片的归属记录 |
| `runtime/kindle_known_hosts` | 自己的 Kindle SSH 主机公钥 |
| `kindle-display.local.json` | 可选的本机 Python 路径配置 |

依赖更新命令：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 适用范围

- 适用机型：Kindle DX Graphite / B009 / 2.5.8（升级到 3.x 的 DXG 不在本指南范围内）。
- 实测环境：Windows 11 x64、Python 3.13、Paramiko、Pillow。
- 连接方式：USB 直连网络（电脑 `192.168.2.1` → Kindle `192.168.2.2`）。

## 源码与构建

- `app/KindleMessageBoard.cs`：Windows GUI 留言板程序源码（C# / WinForms）。
- `scripts/kindle-messageboard.py`：DX 休眠封面校验、灰度转换、事务上传与回滚逻辑。
- `scripts/dx_ssh.py`：精简的 DX USBNetwork SSH 通信工具模块。

构建 `KindleMessageBoard.exe`：

```powershell
.\scripts\build-windows-app.ps1
```

运行 Python 离线安全测试：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s scripts -p 'test_*.py' -v
```

运行 Windows 排版与界面离线检查：

```powershell
.\scripts\test-messageboard-layout.ps1
```

## 第三方项目

- [NiLuJe legacy Kindle hacks](https://www.mobileread.com/forums/showthread.php?t=88004)
- [Paramiko](https://www.paramiko.org/)
- [Pillow](https://pillow.readthedocs.io/)
