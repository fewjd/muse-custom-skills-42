---
name: muse4ai
description: Local Muse4AI (andrew-babo/muse4ai) Electron app at ~/workspace/muse4ai — claimed Muse video continuation up to ~60s, text edit of frames, MCP/REST/CLI. Use only when user asks for muse4ai. Free MIT software but needs user's own Muse login and consumes that account's quota. Never log in, enable remote/tunnel, or grant staff permission without explicit user confirmation.
---

# Muse4AI 本地安装

- 位置：`~/workspace/muse4ai/`（提交 fad7dcb，版本 2.1.0-beta.4），桌面端在 `desktop/`，总占用约 628MB（源码 91MB + node_modules/Electron + dist 25MB）。
- 2026-12-17 已本地安装并构建：`bun install`（npm ci 因沙箱 chown EPERM 失败，改用 bun；`desktop/bun.lock` 因此有一处版本更新未提交）+ 手动跑 Electron install.js 下载内核 + `bun run build` 成功。
- 启动验证：xvfb 无头启动成功，日志 startup 完成、进程存活至超时被杀后正常退出；未登录任何账号，未监听 MCP 端口 47821。验证用的临时 HOME 已删除，真实 `~/.config/MuseStudio` 未写入。
- 启动命令（无显示器时）：`cd ~/workspace/muse4ai/desktop && xvfb-run -a node_modules/electron/dist/electron . --no-sandbox --disable-gpu`
- Linux 为实验版，真实 Muse 登录未测通；宣称的视频续接 60 秒/文字改画面效果未验证。

## 硬约束

- 不登录用户 Muse 账号，除非他当次明确同意；登录会耗该账号额度，且 Linux 无密钥环时密钥明文 base64 落盘 `~/.config/MuseStudio`，自动化驱动会话有账号限制风险，须先讲清。
- 不开远程隧道/代理，不生成或外发 MCP API key，不给 staff 权限；MCP 默认本地 127.0.0.1:47821。
- free-only：软件免费，不付费、不买额度；自动更新只在用户点击后才下载安装，不要擅自更新。
- 与 Meta/Muse 无隶属关系，非商用声明见仓库 README。
