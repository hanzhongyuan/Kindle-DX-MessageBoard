# Kindle DX MessageBoard

**English** | [简体中文](README.md)

[![Version](https://img.shields.io/badge/version-v1.0.2-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%2011%20x64-lightgrey.svg)](#requirements--scope)

![Kindle-DX-MessageBoard Preview](assets/preview.svg)

Turn a **Kindle DX Graphite (B009 / firmware 2.5.8)** into a clean desktop **e-ink sleep-screen message board / todo board**. Compose and preview notes on Windows, send them over USBNetwork, then unplug — your notes stay crisp on the e-ink sleep screen with zero battery drain.

> Split from the original all-in-one repository. Looking for the other Kindle tools?
> - **Kindle DX Extended Monitor**: [Kindle-DX-Monitor](https://github.com/hanzhongyuan/Kindle-DX-Monitor)
> - **Kindle Paperwhite 2 Wi-Fi Message Board & Offline Clickable Todo**: [Kindle-PW2-MessageBoard-Todo](https://github.com/hanzhongyuan/Kindle-PW2-MessageBoard-Todo)

## Key Features

- **Customizable Layout & Live Preview**: Supports **1–30 rows**, any installed Windows font, **12–120 px** font size, **Auto-Fit**, and **Portrait (`824×1200`) / Landscape (`1200×824`)** modes.
- **Persistent Local Drafts**: Multiline editor with full `Ctrl+A / C / V` support; auto-saves drafts (`runtime/messageboard-draft.txt`) and layout preferences (`runtime/messageboard-layout.json`).
- **Non-Destructive & Reversible**: Uses an owned bind mount over the screensaver directory without modifying firmware or original screensavers; one-click **Restore Original Screensaver**.
- **Lightweight Setup**: No Virtual Display Driver, TightVNC, PowerShell 7, or Kindle VNC client required.

## Quick Start

1. Download the latest release ZIP from **[Releases](https://github.com/hanzhongyuan/Kindle-DX-MessageBoard/releases)** (or **Code → Download ZIP**) and extract the full folder.
2. Follow the [DX Beginner Setup Guide (Chinese)](docs/BEGINNER_GUIDE.zh-CN.md) to configure USBNetwork, Python, and `runtime/kindle_known_hosts`.
3. Connect your Kindle DX via USB, launch **`KindleMessageBoard.exe`**, edit and preview your notes, then click **Send to Kindle**.

> Note: Messages persist across normal sleep and unplugging. A full Kindle reboot clears the temporary bind mount — simply send again.

## Requirements & Scope

- **Device**: Kindle DX Graphite (B009, firmware 2.5.8).
- **Host OS**: Windows 11 x64, Python 3.13 + `paramiko` + `Pillow`.
- **Link**: Direct USBNetwork (`192.168.2.1` → `192.168.2.2`).

## Build & Test

```powershell
# Build KindleMessageBoard.exe
.\scripts\build-windows-app.ps1

# Run Python offline safety tests
.\.venv\Scripts\python.exe -m unittest discover -s scripts -p 'test_*.py' -v

# Run Windows UI & layout offline checks
.\scripts\test-messageboard-layout.ps1
```

## License

Released under the [MIT License](LICENSE).
