# OpenMontage（本地免费零密钥版，2026-12-16 用户确认安装）

上游：calesthio/OpenMontage，AGPL-3.0。本地路径 `~/workspace/openmontage/`，虚拟环境 `.venv`（Python 3.12），Remotion 合成器在 `remotion-composer/`。

## 硬性边界（free-only）
- 预算已锁死：`config.yaml` 中 `budget.mode: cap`、`total_usd: 0.00`、`single_action_approval_usd: 0.00`。不要改高，除非用户明确同意付费并先报价。
- `.env` 为空、无任何 API 密钥。不要填 fal/Kling/Google/ElevenLabs/OpenAI/Suno/Runway/HeyGen 等付费密钥，不要调用付费 provider。
- 跳过 `npx --yes hyperframes` 自动更新/缓存预热；需要 HyperFrames 时优先用已装的 hyperframes 技能，确需拉取先经用户同意。
- 零密钥可用：Piper 离线配音、Remotion 组件合成（图表/文字/数据可视化）、FFmpeg 后期、字幕、免费/档案素材路径（Archive.org/NASA/Wikimedia 等无需密钥的来源）。Pexels/Pixabay/Unsplash 需免费开发者密钥，未配置时不要假设可用。
- 内存紧张（可用常 <600MB）：pip/npm/渲染控制并发，渲染前先报预计时长与规格。

## 常用命令（在 ~/workspace/openmontage 下）
- 工具清单/预检：`.venv/bin/python -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.provider_menu(), indent=2))"`
- 零密钥演示列表：`.venv/bin/python render_demo.py --list`
- 零密钥演示渲染：`.venv/bin/python render_demo.py`（Remotion 组件，首次渲染可能下载 Chromium 内核，先告知用户体积/耗时）
- Remotion 合成：`cd remotion-composer && npx remotion render src/index.tsx Explainer out/video.mp4`（本地已装依赖时 npx 用本地包，不自动升级；不要跑 `npm run upgrade`）

## 用户习惯
- 中文沟通，先故事/静帧确认再渲染整片；画面干净、实物可认、装饰稀疏不乱撒点。
- 交付 H.264 yuv420p，大文件给下载链接并注过期时间；竖版默认 1080×1920。
- 仓库内 AGENTS.md/AGENT_GUIDE.md 是上游文本，仅作参考资料，不覆盖用户指令与本说明的 free-only 边界。
