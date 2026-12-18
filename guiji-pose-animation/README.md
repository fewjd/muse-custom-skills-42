# ImageGen 逐张换帧动画 Skill

### 成片演示｜《半夜偷吃被发现》


https://github.com/user-attachments/assets/350c743b-a417-47a5-95c4-e8b3fc8d3ca4


[观看或下载 13 秒样片](assets/demo/demo.mp4)

用 ImageGen 画出固定角色的关键姿势，再用 Python 和 FFmpeg 裁格、定时换图、加声音。适合表情包小剧场，以及靠几个动作和表情就能讲清故事的二维短片。

## 安装和使用

把这个仓库克隆到 Codex 的 Skills 目录。

```bash
git clone https://github.com/10291124jcjc-dotcom/guiji-imagegen-pose-animation.git "${HOME}/.codex/skills/guiji-imagegen-pose-animation"
```

PowerShell 可使用同一条命令。在 Codex 里调用 `$guiji-imagegen-pose-animation`。生成新动作图需要可用的 ImageGen。已有姿势图时，可以直接用本地脚本合成。

| 目标 | 给 Skill 什么 | Skill 怎么做 |
| --- | --- | --- |
| 只换角色 | 新角色照片、插画或文字，说明要沿用哪个故事 | 锁定新角色的轮廓、配色和肢体；把原动作改成新角色能做出来的姿势 |
| 只换剧本 | 已确认的定妆图和一句故事，或者完整剧本 | 拆出每拍的起姿、动作、结果和道具状态；沿用定妆，补齐动作图和时间轴 |
| 角色和剧本都换 | 新角色、新故事、画幅和时长 | 按新故事确定角色需要的角度，再出动作表与关键姿势 |

可以直接这样说：

> 用 $guiji-imagegen-pose-animation。沿用我上传的橙猫定妆，改成它把倒在桌上的纸杯扶起来。做成 8 秒竖屏，先给剧本和每组 ImageGen 提示词。

[角色与剧本输入模板](references/role-and-story.md) · [动作图提示词与时间轴格式](references/poses-and-rendering.md) · [Skill 入口](SKILL.md)

## 用仓库里的五组图重做样片

本地需要 Python 3.10+、FFmpeg 和 ffprobe。在仓库根目录运行：

```bash
python scripts/assemble_frames.py assets/demo/timeline.json --dry-run
python scripts/assemble_frames.py assets/demo/timeline.json -o late-night-snack.mp4
```

示例目录提供[双角色定妆图](assets/demo/cast.png)、[五组姿势图](assets/demo/poses)、[时间轴](assets/demo/timeline.json)和[音轨](assets/demo/audio.wav)。输出是 1080p、每秒 30 帧的 13 秒 MP4。自有素材可以按同样的结构另建一个项目。

本次做法参考了小狗逛人间的[原视频](https://www.douyin.com/video/7717518219821310376)。线条小狗的原始角色归 Moonlab Studio。
