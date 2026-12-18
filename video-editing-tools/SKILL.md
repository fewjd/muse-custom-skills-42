# 视频剪辑工具三件套（本地免费版，2026-12-16 用户确认补装）

来源：X @octopusaia 推荐的免费视频工具链中本地尚缺的三件。全部 free-only、无账号、无 API 密钥、无付费调用；不要为它们注册付费服务或填密钥。

## 1. auto-editor 31.12.0（自动剪无声段）
- 隔离环境：`~/workspace/.venv-auto-editor/`（约 59MB，Unlicense，无 Python 依赖，自带二进制）
- 帮助：`~/workspace/.venv-auto-editor/bin/auto-editor --help`
- 剪掉无声段（默认 edit=audio、when-silent=cut）：
  `~/workspace/.venv-auto-editor/bin/auto-editor input.mp4 -o output.mp4`
- 常用：`--margin 0.2s` 保留停顿边缘；`--edit motion` 按画面动静剪；`--export premiere|resolve|final-cut-pro|shotcut|kdenlive` 只导出工程不渲染；`info`/`levels` 子命令先探查素材。
- 注意：`whisper` 子命令可能下载模型，本地已有 faster-whisper（`~/workspace/.venv-whisper`），优先用现成的，不要重复下载大模型。

## 2. MoviePy 2.2.1（代码剪辑/合成）
- 隔离环境：`~/workspace/.venv-moviepy/`（约 268MB，MIT；依赖 numpy/pillow/imageio/imageio-ffmpeg 等，其中 imageio-ffmpeg 自带一份 ffmpeg 二进制占大头）
- 用法：`~/workspace/.venv-moviepy/bin/python script.py`，`from moviepy import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip, concatenate_videoclips`
- 适合：裁剪拼接、变速、画中画、文字/图片叠加、音频替换混音等脚本化剪辑；大批量逐帧像素 MV 仍优先现有 Python+FFmpeg 管道（内存更低）。
- 交付仍遵守：H.264 High yuv420p（write_videofile 时 codec="libx264"，必要时 ffmpeg_params 显式 `-pix_fmt yuv420p`）、60fps 按需、大文件给下载链接注过期。
- 已知小怪：pip 报告 2.2.1，但 `moviepy.__version__` 打印 2.1.2（上游版本字符串未同步），以 pip 为准。

## 3. Openverse（免费素材搜索，免密钥）
- 无需安装：官方 API `https://api.openverse.org/v1/` 匿名可用（有速率限制），本地脚本 `scripts/openverse_search.py`（纯标准库）。
- 搜图：`python3 ~/workspace/custom-skills/video-editing-tools/scripts/openverse_search.py "christmas tree" --license cc0,pdm`
- 搜音频：加 `--kind audio`。`--json` 输出原始 JSON。
- **授权铁律**：Openverse 是聚合搜索，每条素材授权不同。默认已加 `license_type=commercial`，但仍会出现 by-sa（署名+相同方式共享）等；商用（DANSE 单色）优先 `--license cc0,pdm`，用 by 必须署名，by-sa/nc/nd 先向用户说明再用。下载前核对输出的 license/attribution/foreign_landing_url。

## 用户习惯
- 中文沟通；先静帧/小样确认再渲整片；画面干净、实物可认、装饰稀疏。
- 内存紧张（可用常 <1GB）：渲染控制并发，先报规格与预计耗时。
