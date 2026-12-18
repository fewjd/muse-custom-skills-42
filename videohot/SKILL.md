---
name: videohot
description: VideoHot 本地对标拆解工作台 Linux 核心版。盯爆款、转口播、拆带货句时用。只绑本机，不填抖音Cookie、不装视频号证书/代理、不配付费Key。
---
# VideoHot (Linux core)
- 启动: `cd ~/workspace/videohot && .venv/bin/python run_linux.py` -> http://127.0.0.1:7800/
- 说明见 ~/workspace/videohot/LOCAL-README.md
- 禁止: 填抖音 Cookie、装根证书/开代理、配付费 API Key、开自动更新/对外暴露服务；视频号同步 Linux 不可用。
- 本地 ASR SenseVoice INT8 + Silero VAD 已下载到 ~/workspace/videohot/data/models（约231MB），已本地转写验证。
