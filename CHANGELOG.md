# 更新日志 (Changelog)

## v1.0.2 (2026-12-08)

- 新增高清矢量展示图 `assets/preview.svg` 并嵌入中英文 README 顶部。

## v1.0.1 (2026-12-08)

- 新增 MIT 开源许可证（`LICENSE`）。
- 新增英文版文档 `README_EN.md`，并在 `README.md` 顶部添加中英切换入口与版本/协议徽章。
- 同步发布 GitHub Release `v1.0.1` 并配置仓库 Topics 标签。

## v1.0.0 (2026-12-08)

- 从原综合仓库独立拆分出 Kindle DX Graphite 休眠封面留言板项目。
- 抽离 `scripts/dx_ssh.py` 独立 USBNetwork SSH 工具模块，完全解耦原显示器控制器脚本。
- 精简 `app/KindleMessageBoard.cs` 与 `scripts/build-windows-app.ps1`，仅保留 DX 留言板 GUI 与构建逻辑。
- 适配 `scripts/MessageBoardLayoutChecks.cs` 与 `scripts/test-messageboard-layout.ps1`，保留全部离线排版检查与 Python 单元测试。
