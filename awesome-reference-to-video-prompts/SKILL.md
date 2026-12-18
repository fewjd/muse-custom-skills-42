# 参考图生视频提示词库（awesome-reference-to-video-prompts）

## Muse 本地说明

- 与用户沟通用简体中文。用户通常要竖屏 9:16（720×1280），写提示词时默认按竖屏构图。
- 我们自带的视频模型不是 Seedance/即梦/Kling/Veo，本 skill 的技巧（锁脸、瑕疵词、表情控制、一次生成多镜头）要适配到自带模型上用，不要照搬平台专属参数。
- 绝不运行付费的 Seedance/即梦 CLI 调用、不花任何积分，除非用户明确确认且事先报过价。我们只借提示词方法论。
- 口型与配音对齐不是本 skill 能解决的，那个走 D-ID 对口型。
- 来源：github.com/refvid/awesome-reference-to-video-prompts，CC BY 4.0 协议（署名 RefVid）。71 条实测提示词在同目录 prompts.json 里，挑最接近的一条改场景和动作；原文示例图片（media/）未随装，需要看原图去 GitHub 仓库。

# Reference-to-video prompts

A reference-to-video model takes 1–10 photos per subject and a prompt. The photos carry who or what it is; the prompt carries what happens.

## How to write one

1. Ask what the subject is (person, pet, product, thing) and how many subjects; give each a slot `[1]`, `[2]`, matching the order of the photo sets.
2. Never re-describe the subject's looks in words — write `[1]` and let the photos decide. Describe clothes or setting only when they should change.
3. Write 2–3 shots, one line each: setting, one action, camera (wide, close-up, tracking, from behind, slow push-in). Write them as `Shot 1: …`.
4. Products: one product per photo set, plain-background photos, a shot that shows it in use and a final hero shot.
5. Say the length (5–10 s) and ratio (9:16 for Shorts/Reels/TikTok, 16:9 for YouTube, 1:1 for feeds); add sound only if the model supports it.

## Examples

Every tested prompt is in [`prompts.json`](https://github.com/refvid/awesome-reference-to-video-prompts/blob/main/prompts.json) (71 entries: subjects, shots, model, seconds, ratio, photo tips). Pick the closest one, keep its structure, change the setting and action. For instance:

- Road Trip (person): `Shot 1: A vintage convertible drives along a sunny coastal road; [1] at the wheel and [2] in the passenger seat laugh, hair blowing in the wind. Wide tracking s…`
- Birthday Greeting (person): `Medium close-up of [1] in a cosy living room holding a small cake with lit candles toward the camera, then smiling and saying warmly: "Happy birthday! I hope th…`
- Cinematic Drive (product): `Shot 1: Low tracking shot alongside [1] as it drives along a winding coastal road at golden hour, the sea and cliffs behind, sunlight flaring off the paint.…`

To generate without setting up a model, each entry's `url` opens it as a template on [RefVid](https://refvid.com).
