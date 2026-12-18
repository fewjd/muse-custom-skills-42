# Changelog — 版本变更日志

记录每次实质改动的动机、内容、影响范围与迁移指南。当前版本 **v0.37.3**（2026-12-09）。
本文件是浓缩版：只留仍成立的行为、实测约束与兼容规则；v0.1.0–v0.37.3 的完整原文条目在文末 Detail Files 的三个归档里。

**加新条目**：在下方「近期版本」顶部插入 `## [X.Y.Z] — YYYY-MM-DD`，写清背景 / 改动 / 影响范围 / 验证 / 迁移；同步 `SKILL.md`、`CONSTITUTION.md`、双 README 的版本号（升版最容易漏 `SKILL.md`），且最近一条的版本号须与 git tag 一致。不要往归档文件加条目。

## 长期成立的规则（各版反复声明，只记一次）

- **兼容**：历次改动均为 additive，旧项目零迁移、直接可跑新校验与导出。例外只有改名双轨读取（见 v0.30.4、v0.31.0、v0.35.0）和已删除文件（见 v0.26.0、v0.28.0、v0.30.0）。
- **质量门**（v0.36.3）：GitHub Actions `.github/workflows/quality-gate.yml`（Python 3.11）在 push / PR 时跑三查——全脚本 `compileall`、`build_index.py --check --deps` 死链门禁、示例项目 × schema 契约校验（Draft 2020-12，依赖 pyyaml + jsonschema）。本地改动后同样跑这三查。
- **索引**（v0.25.0）：`references/cases/INDEX.md` 与 `references/compilers/INDEX.md` 由 `scripts/build_index.py` 从 frontmatter 自动生成，禁止手动编辑；新增案例按 `_TEMPLATE.md` 写 frontmatter 后跑 `--check` 再 `--write`。
- **场景类型**（v0.26.0）：`SKILL.md` 路由树是场景类型的唯一权威源，`build_index.py` 从中解析；加场景只需新建 `references/scenes/<type>.md` 并在路由树加一行。场景参数写在 scene doc 里，不写进 role doc。
- **角色文件写法**（v0.26.3）：Agent Prompt 只声明读什么、参考哪节；HOW 细节下沉到各 role doc 的技法子节。改字段先改 `metadata/fields.yaml` 声明消费者，再改消费方。
- `SKILL.md` 不再强制 ≤3,000 字符（2026-09-28 用户指示：效果优先），v0.29.0 的瘦身目标已作废。

## 近期版本

## [0.37.3] — 2026-12-09

Google Flow S01 实拍出片反哺。S01 在 Flow（`Omni 1.2 Flash`）以「分镜图 + Flow 角色卡」走参考图生视频一次过：`1920×1080, 24fps`，4s 实扣 12 点，下载内置 `1080p 已高清重塑`。

- 实测计费 **3 Credits/s**；Reference-to-Video 近 1:1 保构图并可绑定角色卡；首笔确认可点「在项目中一律批准」。
- 裸贴纯英文 Prompt 会触发 Flow 助手反问模式与参数，故交付控制台与 Markdown 操作卡默认给「📋 复制 Flow 对话指令」（`build_flow_chat_prompt()` 自动拼接模式、模型、首图构图锁定、时长、比例、720p、生成数量 1 个 + 英文 Prompt，贴入直接回车），另保留「仅复制纯英文 Prompt」。
- Flow 附图上限共 **3 项**：分镜图 + 最多 2 项角色/产品参考，校验已按此修正。

## [0.37.2] — 2026-12-09

Google Flow Web 实测，`google-flow-veo` 适配器升至 `measured`（Web 轨实测，Veo API 轨为文档核实）。三条硬约束：纯 Web 沙盒读不了本地磁盘路径；默认模型 `Omni 1.2 Flash` 原生只有 720p/360p，1080p 靠界面升频；「首帧图生视频」与「参考图生视频」互斥。固化工作流：Step 0 批量全选 `frames/` 拖入 Flow 库 → 优先纯单张首帧图生视频（720p 出片 + 1080p 升频）→ 漂移镜头切参考图生视频兜底。操作卡对同时有 Start Frame 与 Ingredients 的镜头自动展示互斥与升频提示。

## [0.37.1] — 2026-12-09

生图适配器实测更新 + 交付控制台与分镜板双向联动（`export_html.py` v0.6.0）。

- 火山默认主力生图模型改为 **Seedream 5.5**（`doubao-seedream-5-5-261028`，实测 `--size 2560x1440`、无损 PNG `ark-gen.png`、多参考图路径直传；5.0-lite/4.5 降级保留）。新增 **Google Nano Banana**（Antigravity 内置 `image-generator` / Gemini API `gemini-nano-banana-2.1`），中文包装排版保真、无水印。混合工作流：Nano Banana 做锚点资产，Seedream 5.5 批量多参考首帧。
- 控制台与 3×3 分镜板互跳（`storyboard.html#panel-N` ↔ `compilation-console-*.html#shot-S0N`），出片状态经 `localStorage`（`muse_video_done::<title>`）跨页实时同步；素材引用计数、完整本地输出路径、全片与单镜一键复制包齐备。
- 修复模板 `{{#if}}...{{else}}...{{/if}}` 切分 Bug（已有图片仍重复渲染占位块）；`export_handoff.py` 修复 `output_root` 已含 `renders` 时拼出 `renders/renders` 的隐患。

## [0.37.0] — 2026-12-08

下游编译器三层正交架构，解除原 Phase 7.5 对 Seedance 2.0 的硬绑定（单值 enum、硬编码 `arkcli_command` / 5 槽 / 6 段式 / CNY）。

- Schema 解耦：`model_compilation.target_model` 改自由字符串，新增 `provider`、`delivery_channel`（`api_bundle` / `studio_runbook` / `agent_handoff`）、`adapter_status`、`project_root`、`batch_groups`、`compilations`；`shots[]` 放宽时长/分辨率并新增 `panel_ids`、`shot_intent`、`prompt_mode`（`motion_first` / `full_visual`）、`sub_model`、`negative_prompt`、`camera_control`、`ordered_assets`、`execution`、`cost_estimate`；`file_registry` 新增 `remote_refs`。旧字段 `arkcli_command` / `estimated_tokens` / `estimated_cost_cny` 保留双轨读取。
- `references/model-compiler.md` 瘦身为薄中枢（通用语义 IR + 选模/选载体路由）；`references/compilers/` 放 7 个模型适配器（Seedance 2.0/2.5、Sand.ai MAGI-2、可灵 Kling、阿里 Wan、MiniMax 海螺、Google Flow/Veo、WorkBuddy 通用 Agent）加 `_TEMPLATE.md` 与自动生成的 `INDEX.md`；`references/channels/` 放 3 个交付载体（API 工程包、Web 操作卡、Agent 任务书）。各模型方言细节（海螺 15 个方括号运镜、1080P=6s 硬校验、Wan 的 `characterN` 标签等）以适配器文件为准。
- 新增 `scripts/validate_compilation.py`（按适配器 frontmatter 校验路径存在性、时长/分辨率/比例/槽位、原生音频冲突、JSON 语法、字幕挂载干跑）与 `scripts/export_handoff.py`（带本机绝对路径的一键复制交接包）；`export_html.py` 升为交互式交付控制台。
- 迁移：既有 Seedance 2.0 项目零破坏，直接跑新校验与导出。

## [0.36.7] — 2026-09-30

README 版式：实测成片（结果）移到项目实测（过程）之前。v0.36.4–v0.36.6 为同一批上架工作——`guangdong-slipper`《把广东省拖拍成奢侈品大片》90s 全链路实测的画廊、GitHub Pages 在线预览包（分镜 / 编译预览 / 文学剧本 / Phase 1 拉片表，`.nojekyll` 静态直出）、3 段实测渲染镜头 MP4 + GIF 内联预览；`.gitignore` 对 `docs/` 图片与 MP4 开白名单例外。

## [0.36.3] — 2026-09-29

仓库质量门 CI 上线，见上方长期规则。

## [0.36.2] — 2026-09-29

README 中英双语重写（38 案例 / 6 角色 / 8+1 阶段口径，定位为通用 Agent Skills，Hermes 仅作示例），新增 `README.en.md` 与 MIT `LICENSE`（© 2026 Jiang Yong Luo），GitHub About 改「中文｜English」格式。旧 README 冻结于 v0.8.1 的统计口径自此作废。

## [0.36.1] — 2026-09-29

`validate_state.py` 新增 Phase 7 软检查 `check_subtitle_bindings`：字幕 `panel_id` 悬挂、无 `panel_id` 未绑定条目均警告，非阻塞。

## [0.36.0] — 2026-09-29

`storyboard[].layout` 枚举 additive 扩展 `extreme-wide` / `extreme-close-up` / `medium-close-up`（按示例项目实测值，示例本身不动）；生成门禁只依赖 `wide` / `establishing`。

## [0.35.1] — 2026-09-29

音频适配参数按官方文档回填（未实测，试跑后才升级为实测）：MiniMax Music 3.0 与火山 DoubaoVoice 配音（`seed-audio-1.0`，单次 ≤120s，支持词级时间戳字幕）的端点与参数表在 `references/audio-gen-routing.md`。注意可用性公告：2026-08-20 起 MiniMax 音乐付费接口不对新用户开放、免费接口停止，替代为 MiniMax Audio 产品或开源 `MiniMax-Music3`。

## [0.35.0] — 2026-09-29

批次 F3 音频路线。新增 `references/audio-gen-routing.md`：路线 R1 原生 / R2 外部 / R3 无 / R4 混合，未适配模型读官方文档处理，含商用授权提示。执行边界是只编译指令、编译后询问引导，不直接生成。Schema 新增顶层 `audio_gen`、`sound.narration` 对象化（8 参数）、`asset_type` 增加 `audio`；Phase 5 末尾询问路线（步骤 3b），Phase 7.5 接入。旧声音字段名 `sfx_map` / `silence_strategy` / `reference_tracks` 废止，旧测试数据不迁移、走 deprecated 双轨。

## [0.34.0] — 2026-09-29

批次 F2 字幕解耦。顶层 `subtitles[]` 独立于剧本，`panel_id` 为主挂载、`scene_id` 兼容；属性最小集为 serif/sans、bottom/top/center、zh/en/bilingual；文案默认由 dialogue 派生。硬纪律：**字幕不进 video prompt**，只进 `model_compilation.subtitles[]` 烧录 spec；挂载孤儿警告；SRT 导出为后续可选。Phase 4 派生、Phase 6 绑定、Phase 7 确认门禁含字幕检查。

## [0.33.0] — 2026-09-29

批次 F1 资产化。`file_registry` 条目可带 `asset` 三键：`asset_type`（`character` / `product` / `key_shot` / `prop` 预留）、`asset_id`（`char_` / `prod_` / `shot_` / `prop_` 前缀）、`is_canonical`（每资产至多 1 张代表图，优先级用户原照 > 生成图）。Phase 3.5 步骤 0.5 是资产生成门禁：先列候选清单，用户决策是否生成及范围。无 `asset` 键的旧条目按既有命名约定解析，零破坏。`validate_state.py` 有对应的 Phase 7 软检查。

## [0.32.1] — 2026-09-29

批次 E 债务清偿。Schema 补齐 `script.character_bible[]` 完整定义、`script.synopsis`、`scenes[]` 的 `summary` / `emotional_curve` / `narrative_function`，`vfx.transitions[].to_scene` 可为 null（收官转场无目标场景）。命名统一：阶段口径「8 阶段 + 1 预留」、`narrative_structure`→`structure`、`slug/setting`→`scene_title/location`。当时未批准而维持现状的：视频侧本地通道实测、`build_index` G5 升级、约 180 条技法相似警告（多为跨角色通用词误报，引用该数字前先重跑核对）。

## [0.32.0] — 2026-09-29

批次 D 生图模型路由解耦：不锁 Seedream，先让用户选生图模型（镜像视频侧选模流程），skill 无参数的模型查其官方文档。新增 `references/image-gen-routing.md`、顶层 `image_gen`（自由字符串）、`storyboard[].refs_used` 溯源、`shots[].panel_id` 作为 first_frame_ref 解析键；参考图可注入生图，分镜图可进编译链。已生成未登记的 panel 在 Phase 7 软警告。

D0 实测钉定（2026-09-29，Windows / arkcli v1.0.1，Seedream 4.5 时代，默认模型已由 v0.37.1 升 5.5）：参考图通道 `--input 'ref:file://D:/<正斜杠路径>'`（两斜杠 + 盘符）单/双参考均通；`@路径` 全系失败（invalid port）、三斜杠 `file:///` 与 `data:` 均失败；`--size` 下限约 3.69M px；输出固定名 `ark-gen.jpeg` 须改名；「AI生成」水印去不掉（`--watermark=false` 无效）；dry-run 的 `validated: true` 不代表真能跑；`arkcli docs *` 需要未配置的 `ARK_DOCS_MCP_URL`。

## [0.31.0] — 2026-09-28

批次 C 参考图引用链。顶层 `file_registry`（file_id / local_path / role / weight / source / credit / origin_url）为全管线注册表，旧 `model_compilation.file_registry` 双轨读取；`references/reference-image-over-text.md` 是引用纪律的权威源，`references/free-image-sources.md` 给免版权图源降级链（Wikimedia Commons 免 key → Unsplash/Pexels/Pixabay 会话级 key → 请用户补充，须标注来源并下载本地化）。Phase 7 子步骤 6.5 先选模型，Phase 7.5 导出编译预览 HTML 后须用户二次确认；Phase 1 步骤 4c 登记用户参考照片，Phase 6 步骤 4.5 可选获取实景参考图。角色参考图 weight≥0.8 但 characters 未引用时 Phase 3 警告（非阻塞）。

## [0.30.4] — 2026-09-28

Schema 还债收尾。补定义：`director_notes.has_characters` 三态、`visual_dev.style_direction`、`palette[].visual_cause` 与 `visual_dev.visual_cause` 双写、`scene_composition`、`world_building`、`characters[]` rich 结构（`visual_profile` 支持单角色 object 与群体 array 双形态）、`palette[]` 场景级结构与色板双风格并存。旧命名全仓统一：`color_palette`→`palette`、`mood_references`→`style_refs`、`character_design`→`characters`（`wardrobe.color_palette` 子字段保留），旧名保留双轨读取；`prompt_assembler.py` 的 `core_props` 死读改为 `key_props`。

## [0.30.3] — 2026-06-30

封面生成在 Phase 7 确认门禁通过后（步骤 7）由用户显式选择触发，数据来自 `project.*` / `visual_dev.*` / `storyboard[]`，不依赖 Phase 7.5 的 `model_compilation`，零费用，建议发布前生成。

## [0.30.2] — 2026-06-30

Phase 7 导出移到确认门禁之后，并显式询问导出格式（分镜技术表 Excel / 文学剧本 HTML / 视频封面）；HTML storyboard 已在门禁中生成，不重复导出。

## [0.30.1] — 2026-06-29

Phase 6 步骤 5 改为显式询问是否调用 image_gen 生成分镜图（含跳过后的回退提示）；Phase 7 新增 HTML storyboard 确认门禁，为唯一最终确认关卡，四选项（确认 / 就地修改 / 定向重生成 / 完整回退）+ 30s 默认通过。信任链：用户确认的 storyboard 参考图 → `model_compilation` 的 file_id → 下游模型实际用图。Phase 8 下游工具引导仅预留未建设，只引导不执行。

## [0.30.0] — 2026-06-29

Phase 7.5 模型编译层诞生：Creative Package（给人读）与模型调用指令（给模型消费）之间加编译层。编译器是只读消费者，不改上游数据、不发网络请求；Fast-Track 管线不纳入编译；`prompt_trace` 存主 JSON；Phase 7 确认后自动进入编译；质量级别 INSUFFICIENT 时暂停等用户确认。原 `references/seedance-model-compiler.md` 内容吸收后删除。当时的六段式 prompt 与 5 槽分配是 Seedance 方言，v0.37.0 后以各模型适配器为准，不再是通用规则。

## 更早版本（浓缩）

### v0.29.0 — 2026-06-29

- Art Director 反主观化：色调方案新增 `visual_cause`，把情绪标签翻译成光的方向/色温/强度/大气效果等视觉参数，`mood` 保留不替代；禁止只给情绪形容词。
- Phase 3.5 风格定样（条件性）：Phase 4 前先出 2-3 张场景 moodboard + 每角色 1-2 张概念图，用户看图确认锁定风格，避免风格跑偏后 Phase 4-5 白做。
- Director 审核严重度三级：CRITICAL 阻塞（2 轮未修复→REJECT）、SUGGESTION 质量性（2 轮后可带条件通过）、NITPICK 打磨性（不消耗 loop 配额，单独出现直接通过）。
- 新增 `references/downstream-integration.md` 与 `references/meta/verification-checklist.md`（CRITICAL/SUGGESTION/NITPICK 三级交付验证）；CONSTITUTION 禁止模式扩至 12 条，含 2 轮上限。数据流图改为 8 阶段串行 + Phase 4 内链（旧「并行」标注作废）。

### v0.28.0 — 2026-06-18

参考视频拆解管线与案例拉片层。用户给参考视频要求复刻时走 Phase 1 步骤 2.5：获取/预处理 → 逐镜头拉片表 → 用户校准 → 聚合技法摘要（6 个条件性维度：narrative / cinematography / color+scene / character / sound / vfx）写入 Project State；下载失败告警并问替代方案，不降级不猜测。高质量案例带拉片附录（场景分组总览表 + 6 角色分段 + 分镜精选帧，帧存 `references/cases/assets/<id>/`），校准顺序固定为先拉片表、用户确认、再批量抽帧、逐张 vision 验证。教训：`video_analyze` 识别错误率不低——LJZ-COFFEE 14 镜纠正 6 处，PUDONG-CAT 28 镜纠正 9 处（32%，含 3 处地标完全误认），逐帧 vision 复核不可省。稀疏镜头索引 `shot_index[]` 已删除（拉片表时间码足够）；早期设计文档 `pull-sheet-layer-design.md`、`pull-sheet-implementation.md` 已删除，`_TEMPLATE.md` 与案例文件为权威源。

### v0.27.1 / v0.27.0 — 2026-06-18

角色身份层闭环。Phase 2 Writer 产出 `script.character_bible[]`（identity：archetype/personality/background/motivation/flaw/role_arc；voice：speech_style/pace/catchphrase/vocal_quality）为角色权威源；Art Director 把 identity 翻译为视觉，Writer Phase 4 与 Sound Phase 5 读 character_bible，不再从 `visual_profile` 逆推身份。Director 在 Phase 2/3/4/5 门控点做角色专项检查，identity 泛化时不得通过 Phase 2。拆解聚合维度由 5 扩为 6（加 character，color 改 color+scene），拉片表字段与维度 1:1 对应。

### v0.26.3 – v0.26.0 — 2026-06-18

- 角色消费全链路：Writer 读场景地点定对白语境、DP 读地点定光源动机；技法子节 `§角色驱动对白`、`§角色材质与灯光`、`§角色体型与构图角度`、`§角色声音签名设计` 承载 HOW。`director_notes.has_characters` 由管线 Phase 1 提取，不进 Director prompt；Director Vision 模板含「核心场景/地点」。
- `visual_dev.scene_composition[]` 成为 Phase 3 通用产出（每场景前/中/远景布局、核心道具、视觉重心、深度策略），`world_building` 只是 sci-fi 叠加层；各 scene doc 补 7 维视觉策略参数。
- 架构一致性：场景参数下沉 scene doc；手动元数据 `metadata/registry.yaml` 与 `metadata/dependencies.yaml` 删除，改由 `scripts/inventory.py` 动态清单 + `build_index.py --check --deps` 死链检测替代。

### v0.25.1 / v0.25.0 — 2026-06-17 / 2026-06-16

案例 INDEX 自动化：38 个案例全部加 YAML frontmatter，INDEX 由 `build_index.py` 生成（`--check` / `--write` / `--diff`），校验含命名不一致（编辑距离）、重复 ID、必填字段与场景类型硬校验（`primary_scene` / `secondary_scene` 必须在场景类型集合内；WKW-ML 定为 `custom`，PIXAR-LOGO 次场景定为 `studio-ad`）。一次性迁移脚本 `migrate_to_frontmatter.py` 已完成使命。

### 案例库扩充 v0.24.0 – v0.5.0 — 2026-06-15 / 16

案例由首个 BR2049 扩至 38 个，技法细节以各案例文件与 INDEX 为准，这里只留 ID 与批次：

- v0.5.0：APPLE-WH、NIKE-YCS、APPLE-DB、COSMOS-L
- v0.6.0：WKW-ML（花样年华）、WANDERING-E（流浪地球）、PACIFIC-RIM（环太平洋）
- v0.7.0：OLDSPICE-MAN、JOHNLEWIS-PENGUIN、SONY-BALLS、VOLVO-SPLIT
- v0.8.0：HONDA-COG、GUINNESS-SURFER、APPLE-1984、IKEA-LAMP（案例达 16）
- v0.10.0：OKGO-TOM（music-video 首例）、PIPER（animation 首例）、KOYAANISQATSI（documentary 首例），类型 8/8 全覆盖
- v0.10.1–v0.16.0：LOUVRE-MAP、LJZ-COFFEE、VOLCENGINE-FL、BJIFF-SWIFT、PUDONG-CAT、IPHONE17PRO、MACBOOK-NEO（此后无 v0.17.0 条目）
- v0.18.0–v0.20.0：IPAD-AIR-M4、IPHONE-AIR、APPLE-FLASH、APPLE-EDUCATION、APPLE-EVENT-HIGHLIGHTS
- v0.21.0–v0.24.0：MACHINE-HALLUCINATION（experimental 首例）、ACHROMA、NIO-10TH-LOGO、CHANEL-NO5-FILM、COCA-COLA-HAPPINESS-FACTORY、APPLE-EVENT-LOGO、PIXAR-LOGO（案例达 38）

仍成立的实操教训（v0.19.0）：`video_analyze` 可用于 H.264 视频，此前失败是 AV1 编码导致 400/413，不是工具不支持；YouTube 下载可用 Android client 绕过 bot 检测；两支 1 分钟内配对短片合并为一个案例提取共性公式。

### v0.9.0 — 2026-06-15

阶段门禁：`metadata/phase_gates.yaml` 声明 Phase 2–7 的进入条件（前置审批链、必填字段、软提醒），`scripts/validate_state.py --input <project-state.json> --phase <2-7>` 执行检查，输出 BLOCKERS / WARNINGS / INFO，退出码 0 通过、1 阻塞；default 管线每阶段第 0 步先跑门禁。

### v0.8.1 / v0.4.0 – v0.1.0 — 2026-06-12

地基四版（v0.1.0–v0.4.0）。v0.1.0：`CONSTITUTION.md` 5 条设计宪法、`SKILL.md` 路由中枢、`assets/schemas/project-state.json` 为 6 角色唯一共享接口、案例 INDEX 与 `_TEMPLATE.md`、首个案例 BR2049、`metadata/fields.yaml`；设计决策包括美术定调与人物设定合并为「视觉开发」、新增声音指导角色、Creative Package JSON 标准化、导出用 HTML + Excel。v0.2.0：default（7 阶段，后扩为 8+1）与 fast-track 两条管线、6 个角色文档、4 个场景文档（studio-ad / product-demo / sci-fi / logo-animation）、媒体参考三件（生图指南、角色一致性、工具矩阵）。v0.3.0：脚本与模板——`format_script.py`、`storyboard_grid.py`、`prompt_assembler.py`、`export_html.py`、`export_xlsx.py`（依赖 openpyxl）、`moodboard_compare.py` 及 Markdown/HTML/Excel 模板。v0.4.0：两个可再生示例项目 `assets/examples/studio-ad-full/`（「光影之间」，5 场景 7 分镜）与 `assets/examples/sci-fi-short/`（「最后的记忆贩」，8 场景 8 分镜 1 角色），按各自 README 命令重新生成产出。v0.8.1 的 README 场景表与工具矩阵扩充已被后续版本覆盖。

## Detail Files

- `~/workspace/custom-skills/muse-video-skill/metadata/CHANGELOG-archive-0.30-0.37.md` — v0.30.0 至 v0.37.3 的完整原文条目（背景、逐文件改动清单、验证记录、迁移说明）。查某版的完整细节、文件清单或验证过程时用 `muse.read` 打开。
- `~/workspace/custom-skills/muse-video-skill/metadata/CHANGELOG-archive-0.16-0.29.md` — v0.16.0 至 v0.29.0 的完整原文条目，含拉片纠正明细与角色身份层、INDEX 自动化的完整讨论。查该段版本细节时用 `muse.read` 打开。
- `~/workspace/custom-skills/muse-video-skill/metadata/CHANGELOG-archive-0.1-0.15.md` — v0.1.0 至 v0.15.0 的完整原文条目，含每个早期案例的技法清单与地基四版的完整记录。查早期版本细节或案例入选理由时用 `muse.read` 打开。
