# Changelog 归档 — v0.30.0 至 v0.37.3（原文）

> 2026-12-16 从 `CHANGELOG.md` 原样移出的完整条目（动机、文件清单、验证记录、迁移说明）。
> 条目记录的是各版本当时的状态，其中已被后续版本推翻的说法（旧文件名、旧上限、旧结论）仍保留原样；与 `CHANGELOG.md` 浓缩版或较新版本冲突时，以浓缩版和较新版本为准。
> 日常查当前行为与兼容规则先读 `CHANGELOG.md`；需要某版的完整细节时再打开本文件。不要往本文件加新条目——新版本写进 `CHANGELOG.md`。

---

## [0.37.3] — 2026-12-09

### Google Flow S01 1080p 实拍出片反哺：零反问对话指令一键复制 + 3 点/秒精准计费

**背景**：S01 在 Google Flow（`Omni 1.2 Flash`）通过「分镜图 + Flow 角色卡 `乌龙茶主角`」走参考图生视频一次过出片（`1920×1080, 24fps, 9.96 Mbps, AAC 48kHz` 立体声，4s 实扣 12 点数且内置 `1080p 已高清重塑`），但裸贴纯英文 Prompt 会触发 Flow 助手反复询问模式与参数。

**改动**：
- `scripts/export_handoff.py` & `scripts/export_html.py`（v0.6.1）& `assets/templates/export/script-compilation.html`：新增 `build_flow_chat_prompt()`，在交付控制台 Tab 3 与 Markdown 操作卡中默认提供 **「📋 复制 Flow 对话指令」**（自动拼接模式、Omni 1.2 Flash、首图构图锁定、时长、比例、720p、生成数量 1 个 + 英文 Prompt，贴入 Flow 对话框直接回车不触发反问），并保留 **「📋 仅复制纯英文 Prompt」** 按钮；同步修正 Flow 3 项总附图上限校验（分镜图 + 最多 2 项角色/产品参考）。
- `references/compilers/google-flow-veo.md` & `references/channels/studio-runbook.md`：写入 S01 实拍成片验证结论（`3 Credits/s` 精确计费、Reference-to-Video 近 1:1 构图保真 + 角色卡绑定、下载内置 `1080p 已高清重塑`、首笔确认可点「在项目中一律批准」）。
- `README.md` / `README.en.md` / `docs/preview/peach-oolong-wonderland/`：同步版本与在线预览控制台。

---

## [0.37.2] — 2026-12-09

### Google Flow Web 实测规则回写（`google-flow-veo` 升至 `measured`）

**背景**：在《一口坠入桃韵奇境》真实项目浏览器联调 Google Flow 时，实测确认了 3 条与纸面假设不同的硬约束（纯 Web 沙盒无法直读本地磁盘路径、默认模型已升级为 `Omni 1.2 Flash` 仅原生支持 720p/360p 需界面 1080p 升频、「首帧图生视频」与「参考图生视频」互斥）。

**改动**：
- `references/compilers/google-flow-veo.md` & `references/compilers/INDEX.md`：`adapter_status` 升至 `measured`（标注 Flow Web 轨已实测 / Veo API 轨为文档核实）；补充 `google-flow-omni1.2-flash` / `gemini-omni-1.2-flash` 模型标识与 `360p` 分辨率项；固化「Step 0 批量拖库 → 优先纯单张首帧图生视频（720p 出片 + 1080p 升频）→ 漂移镜头切参考图生视频兜底」三步实测工作流。
- `references/channels/studio-runbook.md`、`assets/templates/export/script-compilation.html`、`scripts/export_html.py`、`scripts/export_handoff.py`：在 Web 操作卡 Step 0 提示批量全选 `frames/` 拖入 Flow 画布/库，并在同时存在 Start Frame 与 Ingredients 的卡片上自动展示 Flow 互斥通道与升频提示。
- `README.md` & `README.en.md` & `docs/preview/peach-oolong-wonderland/`：同步更新能力矩阵状态与在线交互预览包。

---

## [0.37.1] — 2026-12-09

### 实测反哺升级：生图模型适配器（Seedream 5.5 + Google Nano Banana）& 交付控制台 × 分镜板双向实时联动

**背景**：在 Google Flow（Veo 3.1）真实项目实测中，验证了最新主力生图模型（火山引擎 Seedream 5.5 与 Google Nano Banana），同时发现了 Phase 7.5 交互式交付控制台与分镜板的 4 项实战 UX 痛点（缺少素材引用计数、缺少完整本地输出路径与复制、缺少控制台与分镜板双向联动且分镜板 `{{else}}` 存在重复占位框 Bug、缺少包含全部参考图/分镜图/输出路径/Prompt 的全套一键复制）。

**改动**：
- **生图模型适配更新（实测驱动）**：
  - `references/image-gen-routing.md`、`references/media/image-gen-guide.md`、`references/volcano-engine-integration.md`：更新火山引擎默认主力生图模型为 **Seedream 5.5**（`doubao-seedream-5-5-261028`，实测支持 `--size 2560x1440`、无损 PNG `ark-gen.png` 输出与多参考图路径直传，保留 5.0-lite/4.5 降级）；新增 **Google Nano Banana**（Antigravity 内置 `image-generator` / Gemini API `gemini-nano-banana-2.1`）实测档，支持高保真中文包装排版与无水印资产输出，并沉淀「Nano Banana 锚点资产 + Seedream 5.5 批量多参考首帧」混合实测工作流。
- **交付控制台 × 3×3 分镜板双向联动与一键复制升级（`export_html.py v0.6.0`）**：
  - `scripts/export_html.py`：修复 `_fill_item()` 与顶层模板引擎 `{{#if}}...{{else}}...{{/if}}` 切分 Bug（消除分镜板已有图片时仍重复渲染 `🎬 待生成` / `⏳ 待审核` 占位块的问题）；新增同目录兄弟 HTML 自动发现与双向锚点链接（`storyboard.html#panel-N` ↔ `compilation-console-*.html#shot-S0N` / `#studio-S0N`）；新增素材引用计数徽标、完整本地输出路径/目录计算，以及全片级（`master-bundle-md` / `all-paths-txt`）与单镜级（`shot-pack-*` / `studio-pack-*`）一键复制载荷生成。
  - `scripts/export_handoff.py`：新增 `infer_output_root()` / `resolve_output_dir()`，修复 `model_compilation.output_root` 已含 `renders` 时二次嵌套拼接 `renders/renders` 的隐患；`build_studio_runbook_markdown()` 同步补充全局素材引用统计、视频输出根目录与逐镜完整输出路径。
  - `assets/templates/export/script-compilation.html` & `assets/templates/export/script-storyboard.html`：新增顶部互跳导航、全局素材统计徽标、输出根目录一键复制、全片完整执行包与全部路径清单一键复制按钮、单镜全套复制按钮、Google Flow 卡片 Start Frame / Ingredients 缩略图与独立路径复制按钮、分镜预览条，以及基于 `localStorage`（`muse_video_done::<title>`）的出片状态跨页实时同步。

**验证**：`python -m compileall -q scripts`、`python scripts/build_index.py --check --deps --quiet`、`python scripts/validate_compilation.py` 全部通过；重新导出 9 镜项目 HTML 核验 0 未替换占位符、0 重复占位框、0 嵌套路径异常。

---

## [0.37.0] — 2026-12-08

### 下游编译器升级：三层正交架构（多模型方言 × 三大交付载体 + 交互式一键复制控制台）

**背景**：原 Phase 7.5 编译器与 Schema、HTML 模板深度绑定 Seedance 2.0（单值 enum、硬编码 `arkcli_command` / 5 槽 / 6 段式 / CNY），既难以扩展至 Seedance 2.5、Sand.ai MAGI-2、可灵 Kling、阿里通义万相 Wan、MiniMax 海螺、Google Flow/Veo 3.1 等多元视频生态，也无法自动化输出 Google Flow 网页工作台操作卡与 WorkBuddy 等通用执行 Agent 的一键复制分场任务书。

**改动**：
- **Schema & 字段元数据解耦（100% 向后兼容）**：
  - `assets/schemas/project-state.json` & `metadata/fields.yaml`：`model_compilation.target_model` 改为自由字符串；新增 `provider`、`delivery_channel`（`api_bundle` / `studio_runbook` / `agent_handoff`）、`adapter_status`、`project_root`、`batch_groups`、`compilations` 多目标存储；`shots[]` 放宽 `duration` / `resolution` 约束并新增 `panel_ids`、`shot_intent`、`prompt_mode`（`motion_first` / `full_visual`）、`sub_model`、`negative_prompt`、`camera_control`、`ordered_assets`、`execution`、`cost_estimate`；`file_registry` 新增 `remote_refs` 多平台远程凭证映射。旧字段 `arkcli_command` / `estimated_tokens` / `estimated_cost_cny` 全保留双轨读取兼容。
- **编译器按需拆分（薄中枢 + 7 适配器 + 3 载体）**：
  - `references/model-compiler.md` 重构为薄中枢（通用语义 IR + 选模/选载体路由 + 确定性校验入口）；
  - `references/compilers/`（新增 9 文件）：`_TEMPLATE.md`、`INDEX.md`（自动生成）、`seedance.md`（2.0 & 2.5）、`sand-magi2.md`（原生 `/v2/generations` + `/v1/assets` + Ark 兼容端点）、`kling.md`（2.5/3.0/Omni/4.0 + `camera_control` JSON）、`alibaba-wan.md`（Wan 2.6/2.7+ I2V/R2V 自动子路由 + `characterN` 标签 + Multi-Shot）、`minimax-hailuo.md`（15 官方方括号运镜表 + 1080P=6s 硬校验 + S2V 分流）、`google-flow-veo.md`（Flow Web 操作卡 + Veo 3.1 SDK 双轨）、`generic-agent.md`（固化 WorkBuddy 实测运动优先 + 优先级通道规则）；
  - `references/channels/`（新增 3 文件）：`api-bundle.md`、`studio-runbook.md`、`agent-handoff.md`。
- **确定性工具链 & 交互式交付控制台**：
  - `scripts/validate_compilation.py`（新增）：读取适配器 YAML Frontmatter 能力边界，执行本地磁盘路径存在性、时长/分辨率/比例/槽位硬约束、原生音频冲突、JSON 语法与字幕挂载干跑校验；
  - `scripts/export_handoff.py`（新增）：确定性生成带完整本机绝对路径的 WorkBuddy 分场/全片 Markdown 任务包、Google Flow Web 操作卡与 API 工程清单；
  - `scripts/export_html.py`（v0.5.0）+ `assets/templates/export/script-compilation.html`：升级为单文件零依赖交互式交付控制台（三视图 Tab 切换、全局本机根路径实时重写、Prompt/路径/API/整场任务书一键复制按钮、XML 标签正确转义、`localStorage` 进度勾选）；
  - `scripts/build_index.py`（v0.2.0）+ `scripts/inventory.py`：自动校验并生成 `references/compilers/INDEX.md`，新增 `compiler` / `channel` 分类。
- **管线与文档同步**：更新 `references/pipelines/default.md`、`references/downstream-integration.md`、`references/media/tool-matrix.md`、`CONSTITUTION.md`、`SKILL.md`。

**验证**：CI 三查（`compileall` / `build_index.py --check --deps` / JSON Schema meta-schema + 全部示例校验）+ `SKILL.md` ≤3000 字符检查 + `guangdong-slipper` 真实项目端到端校验与三载体导出 + 多目标（MAGI-2 / MiniMax / Wan / Kling / Google Flow）合成校验用例全通。

**迁移**：既有 Seedance 2.0 项目零破坏，可直接运行新 `validate_compilation.py`、`export_html.py --compilation` 与 `export_handoff.py`。

---

## [0.36.7] — 2026-09-30

### README 版式调整：实测成片前置

**背景**：用户要求将「实测成片」（成片结果）调整到「项目实测」（制作过程截图）之前——成片优先、先看结果。

**改动**：
- `README.md` / `README.en.md`：「实测成片 / Rendered Shots」节移至「项目实测 / Project Showcase」节之前；版本行更新

**影响范围**：2 文件（双 README 节序调整，不含版本矩阵）。

**验证**：节点顺序复核（成片 → 实测 → 工作流）· build_index 0/0 · EOL 0 MIXED · 线上 raw 复核随推送。

**迁移**：无。

---
## [0.36.6] — 2026-09-30

### 实测成片上架：3 段渲染镜头（GIF 内联循环 + MP4 在线播放）

**背景**：用户挑选 3 段实测渲染镜头（项目共渲染 13 镜）→ README 新增「实测成片」展示（用户批准：GIF 内联 + 点击看原片方案）。

**改动**：
- `docs/preview/guangdong-slipper/renders/`（新增）：3 段 MP4 原片直拷不改码（s1/shot_p3 · s2/shot_p5 · s3/shot_p10，共 ≈12MB）；Pages 在线播放（S2/S3 含立体声）
- `docs/images/renders-0{1,2,3}-*.gif`（新增 3 张）：600px / 10fps / 128 色 GIF 预览（合计 ≈9.7MB，自动循环）
- `README.md` / `README.en.md`：新增「实测成片 / Rendered Shots」节（GIF 内联 + 点击 → MP4）；版本行更新
- `.gitignore`：`!docs/**/*.mp4` 例外（`*.mp4` 全局忽略为既有设计）

**影响范围**：12 文件（新增 6 = MP4 ×3 + GIF ×3；修改 6 = 双 README / .gitignore / SKILL / CONSTITUTION / CHANGELOG，不含本条目）。

**验证**：GIF 目检（抽帧无色带 / 马赛克；抖动克制）· MP4 直拷字节一致 · 线上播放与链接复核（6 链接）· build_index 0/0 · EOL 0 MIXED。

**迁移**：无。

---
## [0.36.5] — 2026-09-30

### 拉片表上架：Phase 1 拆解页在线预览 + README 06 升级可点击

**背景**：Phase 1 拉片分析同样产出了完整 HTML（`shotlist_v1.html`）——按 01–04 同款「图 = 页面截屏 + 点击打开完整页」待遇上架（用户拍板：方案 A）。

**改动**：
- `docs/preview/guangdong-slipper/reference/`（新增预览包）：`shotlist_v1.html` + 80 帧（按页面引用精确打包，2.97MB）；自包含、无外部依赖
- `docs/images/gallery-06-reference-deconstruction.jpg`：画廊 06 图更换为拉片表截图（1239×1495；标题 + 拆解说明 + 完整第 1 节）
- `README.md` / `README.en.md`：06 行改为「图 → 链接拉片表完整页」（与 01–04 同款）；引言改「点击 01–04、06」；版本行更新

**影响范围**：87 文件（新增 81 = reference 预览包；修改 6 = 双 README / 06 图替换 / SKILL / CONSTITUTION / CHANGELOG，不含本条目）。

**验证**：拉片表预览包本地渲染 80/80 全载零损坏 · 隐私扫描 clean（html 无本机路径）· build_index 0 errors / 0 dead links · EOL 0 MIXED · Pages 链接随推送复核（shotlist + gallery-06）。

**迁移**：无。

---
## [0.36.4] — 2026-09-30

### 项目实测画廊：README 实拍截图（单列）+ GitHub Pages 在线预览

**背景**：一次完整实测（guangdong-slipper《把广东省拖拍成奢侈品大片》90s 棚拍广告全链路）后画廊解冻——用户拍板（①6 图 ②单列布局 ③B 方案最完整在线预览）；README 从纯文字升级为实拍画廊 + 可点开的完整成品页。

**改动**：
- `docs/images/`（新增 6 张实拍截图 · 1185px 宽）：分镜总览 / 分镜中段 / 编译预览（S01 展开态）/ 文学剧本（标题页+场景1）/ 成片封面（竖+横合成）/ 参考视频拆解（拉片帧阵列）
- `docs/preview/guangdong-slipper/`（新增自包含在线预览包）：分镜页 + 编译预览（原生 details 手风琴）+ 文学剧本 + 24 张压缩帧（1200px / q5）+ 参考海报；HTML 副本引用改写（.png→.jpg）
- `README.md` / `README.en.md`：新增「项目实测」单列画廊节（6 图 + 图注 + 01–04 点击在线预览）+ 目录树登记 docs/ 行 + 版本行更新
- `.nojekyll`（新增）：Pages 静态直出（跳过 Jekyll 对 md 的渲染处理）
- `.gitignore`：docs/ 图片白名单例外（`!docs/**/*.png` / `!docs/**/*.jpg`，沿既有 assets/examples / cases/assets 例外惯例）
- `CONSTITUTION.md`：目录树登记 docs/ + 版本尾注 v0.36.4

**影响范围**：41 文件（新增 35 = docs 34 + .nojekyll；修改 6 = 双 README / CONSTITUTION / SKILL / CHANGELOG / .gitignore，不含本条目）。

**验证**：预览包本地渲染实测（分镜 19/19 · 编译预览 51/51 图全载零损坏 · accordion 19 组正常）· 隐私扫描（三个 HTML 无本机路径）· build_index 0 errors / 0 dead links · EOL 0 MIXED · Pages 随推送启用并复核链接。

**迁移**：无。

---
## [0.36.3] — 2026-09-29

### 仓库质量门：GitHub Actions CI（语法 / 索引 / 契约）

**背景**：公开仓库质量门补全（用户 2026-09-29 批准，包 3）—— 此前检查依赖本地会话手动执行；CI 上线后每次 push / PR 自动验证。

**改动**：
- `.github/workflows/quality-gate.yml`（新增）：Python 3.11 —— ① 全脚本语法检查（compileall）② build_index --check --deps（死链门禁）③ 示例项目 × schema 契约校验（Draft 2020-12 含 meta-schema 自检；依赖 pyyaml + jsonschema）
- `README.md` / `README.en.md`：目录树登记 CI 行
- `CONSTITUTION.md`：目录树登记 .github/workflows/ + 版本尾注

**影响范围**：4 文件（3 改 + 1 新增，不含本条目与版本矩阵）。

**验证**：本地 dry-run 三步骤全过（compileall ✓ / build_index 0 errors 0 dead links ✓ / 契约 2 示例 0 errors + meta-schema OK ✓）· YAML 解析 ✓ · CI 首跑经 gh run 复核 ✓

**迁移**：无（纯基础设施新增）。

---
## [0.36.2] — 2026-09-29

### 仓库门面收口：README 中英双语重写 + MIT LICENSE + 仓库描述更新

**背景**：公开仓库门面刷新（用户 2026-09-29 批准——画廊另批、About 采用调整版文案）。README 冻结于 v0.8.1（54 文件 / 16 案例 / 7 阶段旧口径 + registry.yaml 幽灵）；仓库无 LICENSE（GitHub 判定 NULL）与英文版；仓库描述为旧格式（非家庭惯例「中文｜English」）。

**改动**：
- `README.md`：全量重写（13 节骨架）——38 案例 / 6 角色 / 8+1 阶段 / 4 导出格式口径更新；通用 Agent Skills 定位（适配任何 AI Agent，Hermes 仅示例）；新增产出 / 门禁 / 开发自检 / 致谢 / 许可证节
- `README.en.md`（新增）：同结构英文版 + 语言互链
- `LICENSE`（新增）：MIT © 2026 Jiang Yong Luo
- `CONSTITUTION.md`：目录树登记 README.en.md / LICENSE 两行 + 版本尾注
- GitHub About：description 更新（调整版中文｜English 文案）

**影响范围**：5 文件（README 重写 + README.en 新增 + LICENSE 新增 + CONSTITUTION + 版本矩阵）。

**验证**：互链双向核 ✓ · 相对链接死链核 ✓ · git grep MIT 核（无第三处）✓ · EOL 保持 ✓ · build_index --check --deps 0/0 ✓ · gh description 读回 ✓

**迁移**：无（纯文档层；脚本 / schema / 管线零改动）。

---
## [0.36.1] — 2026-09-29

### 债务清偿 D2：validate_state 字幕绑定软检查（B-3 缓解第三腿补齐）

**背景**：F 轮债务扫描新发现——评估报告 §2.3 B-3（挂载孤儿）三条缓解中「validate_state 软检查」未实现（F2 批次未动 validate_state.py）。裁定 D2:a——补齐：镜像 check_first_frame_registry 模式，Phase 7 非阻塞软检查。

**改动**：
- `scripts/validate_state.py`：新增 `check_subtitle_bindings`（Phase 7 软检查——① panel_id 悬挂（无对应 storyboard panel）→ 警告；② 无 panel_id 未绑定条目计数 → 警告；均非阻塞）+ 接入 `validate()` 第 8 项

**影响范围**：1 文件 +48/−0 行（不含本条目与版本矩阵）。

**验证**：单测 6 例（空 / 无字幕 / 悬挂 / 未绑定 / 正常 / 混合）全 PASS + 内容断言 ✓ · 双项目 phase 2–7 回归与基线一致（wes-cat P7 保持 1 条既有警告、guangzhou 0，字幕检查零新警告）✓ · 注入副本（绑定存在）零新警告 ✓ · py_compile ✓ · build_index --check --deps 0/0 ✓ · EOL 保持（LF）✓

**迁移**：无破坏性变更（纯新增软检查；无字幕项目行为不变）。

---

## [0.36.0] — 2026-09-29

### 债务清偿 D1：示例数据 × schema 枚举对齐 — storyboard[].layout additive 扩展（扫描驱动）

**背景**：F 轮债务扫描（b01acf6..3ed32cc 区间 + 全仓）新发现——`assets/examples/` 两个示例项目各 4 处 `storyboard[].layout` 使用 `extreme-wide` / `extreme-close-up` / `medium-close-up`，超出最小枚举（wide / close-up / medium / detail / establishing）；此前校验口径（双项目）未覆盖示例。裁定 D1:a——按实测值 additive 扩展枚举（示例教学产物不动）。

**改动**：
- `assets/schemas/project-state.json`：`storyboard[].layout` enum additive +3 值（extreme-wide / extreme-close-up / medium-close-up）+ description 注记（生成门禁仅依赖 wide / establishing）

**影响范围**：1 文件 +1/−1 行（不含本条目与版本矩阵）。

**验证**：meta-schema (Draft 2020-12) ✓ · jsonschema 四口径——wes-cat 0/0 · guangzhou 0/0（保持）· sci-fi-short 4→0 · studio-ad-full 4→0（仅修复项、零新增）✓ · build_index --check --deps 0/0 ✓ · EOL 保持（LF）✓

**迁移**：无 —— 枚举放宽（additive），既有数据零影响。

---

## [0.35.1] — 2026-09-29

### F3.1：音频适配参数回填 — 官方文档核实（需求 C 续）

**背景**：v0.35.0 交付时两处适配章节为「📄 拟制」；用户提供官方文档链接（MiniMax 音乐生成 / 火山 DoubaoVoice 音频生成 HTTP）→ 按文档回填参数。未实测（专项试跑后升级 ✅）。

**改动**：
- **audio-gen-routing.md**：
  - §适配：MiniMax Music 3.0——端点 `POST https://api.minimax.cn/v1/music_generation`、`music-3.0` 模型族（Token Plan / 付费，RPM 120）、`prompt`（≤2000）/ `lyrics`（结构标签；非纯音乐必填 ≤3500）/ `is_instrumental` / `lyrics_optimizer` / `audio_setting`（44100 · 256000 · mp3）/ `output_format`（hex / url 24h）参数表 + 官方调用示例；**收录可用性公告**（2026-08-20 起付费接口不对新用户开放、免费接口停止——替代：MiniMax Audio 产品 / 开源模型 `MiniMax-Music3`（HF / ModelScope））
  - §适配：配音（TTS）——火山 DoubaoVoice 音频生成：端点 `POST https://openspeech.bytedance.com/api/v3/tts/create`、`X-Api-Key` 鉴权、`seed-audio-1.0`（16 语种 + 时间轴控制）、`text_prompt` 三模式（纯文本 / 参考音频 `@音频N`≤3 / 参考图片≤1）、`audio_config`（format / sample_rate / speech_rate / loudness_rate / pitch_rate / `enable_subtitle` 词级时间戳）、单次 ≤120s、水印与内容制作信息字段 + 与 `sound.narration` 映射建议（专项细化）
  - §音频路线选择：新增「音乐可用性提示」段
- **downstream-integration.md**：MiniMax / 火山方舟两行更新（含可用性警示与开源替代）

**影响范围**：2 文件 +版本矩阵。

**验证**：官方文档双源抓取成功（r.jina.ai 渲染通道，MiniMax 8.1KB / 火山 7.8KB）✓ · EOL 保持 ✓ · build_index 0/0 ✓

**迁移**：无（文档内容更新，无 schema / 管线变更）。

---

## [0.35.0] — 2026-09-29

### 批次 F3：视频配乐与配音 — 可选路线 + 解耦（需求 C）

**背景**：三项新需求裁定 C 组——路线询问 Phase 5 末尾（C1）；音轨文件 registry + 清单 audio_gen（C2）；新建 audio-gen-routing.md（C3）；执行边界＝仅编译指令 + 编译后询问引导；音乐首批适配 MiniMax Music 3.0；配音规划火山方舟·暂不测试（C4）；sound.narration 对象化（C5）；询问规则镜像 + 商用授权行（C6）；sound 命名漂移随批修正（D1）。

**改动**：
- **新增 `references/audio-gen-routing.md`**：§音频路线选择（R1 native / R2 external / R3 none / R4 mixed）+ §未适配模型处理 + §音轨登记规则 + §适配：MiniMax Music 3.0（📄 拟制·待专项）+ §适配：配音（火山方舟规划）+ 商用授权提示
- schema：顶层 `audio_gen`（route / music{target_model, brief, segments} / voice{target_tool, params, lines} / sfx{sources} / _meta）；`sound.narration` 对象（8 参数）；`file_registry.asset.asset_type` 枚举 + `audio`
- fields.yaml：audio_gen ×4 + sound.narration + sound 3 条补注册（music_refs / narration_language / silence_usage）+ file_registry.asset 描述更新
- default.md：Phase 5 产出行命名修正 + 步骤 3b（音频路线询问）；Phase 7.5 输入/产出 + 步骤 4h + 步骤 7b（音频模型引导）
- sound-designer.md：产出位置命名修正 + sfx_notes + 旁白模板对象化注记 + 音频生成 brief 能力
- tool-matrix.md / CONSTITUTION（目录树 + 数据流框线）：命名漂移修正 + audio-gen-routing 入树
- reference-image-over-text.md：资产协议表 + 音频资产行
- model-compiler.md：输入表 + §音频编译（分支 + 对轨纪律）
- validate_state.py：资产检查支持 `audio` 类型/前缀
- script-storyboard.html + export_html.py：声音设计区（music / refs / narration / silence / sfx / 路线；无声音项目自动隐藏）

**影响范围**：13 文件（12 改 + 1 新增）+317/−15（不含本条目与版本矩阵）。

**验证**：meta-schema ✓ · 双项目 0/0 ✓ · fields 79 路径解析（余 1 设计性）✓ · EOL 0 MIXED ✓ · py_compile ×2 ✓ · 资产检查 audio 单元 1/1 ✓ · **渲染冒烟**（有/无声音双态：声音区正确显隐、0 占位符泄漏）✓ · build_index 0/0 ✓

**迁移**：无破坏性变更（全 additive）；声音文档命名对齐实现（旧文档名 sfx_map / silence_strategy / reference_tracks 废止——测试项目旧数据不迁移，随 deprecated 双轨）。

---

## [0.34.0] — 2026-09-29

### 批次 F2：视频字幕文案 — 解耦层 + 故事板联动（需求 B）

**背景**：三项新需求裁定 B 组——顶层 `subtitles[]` 解耦（B1）；下游交付＝编译 spec + 展示（B2，SRT 后续可选）；panel 为主挂载 + scene 兼容（B3）；属性最小集 serif/sans · bottom/top/center · zh/en/bilingual（B4）；文案来源 dialogue 派生默认 + design/narration 可选 + 审核纳入（B5）。

**改动**：
- schema：新增顶层 `subtitles[]`（optional）——subtitle_id / panel_id（主挂载）/ scene_id / text_zh / text_en / language_mode / font_family / position / source / timing_note / speaker；`model_compilation.subtitles[]`（字幕合成 spec：名义时间轴 + 样式 + style_note）
- fields.yaml：注册 `subtitles` + `model_compilation.subtitles`（version_added 0.34.0）
- default.md：Phase 4 产出行 + 步骤 1b（Writer 派生/手写字幕）+ 审核字幕检查；Phase 6 输入/产出行 + 步骤 2b（panel 绑定）；Phase 7 确认门禁文案含字幕；Phase 7.5 输入/产出 + 步骤 4g + 步骤 8 核对
- script-storyboard.html + export_html.py：卡片新增 `_subtitles` 字幕行（`build_subtitle_line`：文本 / 语言·字体族·位置；未绑定条目跳过）
- script-compilation.html：shot 卡片新增「字幕（烧录 spec）」块
- model-compiler.md：新增 §字幕合成 spec（纪律：**字幕不进 video prompt**；挂载孤儿警告；SRT 后续可选）
- verification-checklist.md：字幕三项检查（悬挂 / dialogue 一致性 / 双语匹配）

**影响范围**：8 文件 +161/−11（不含本条目与版本矩阵）。

**验证**：meta-schema ✓ · 双项目 0/0 ✓ · fields 71 路径解析（余 1 设计性）✓ · EOL 0 MIXED ✓ · py_compile ✓ · **渲染冒烟**（注入测试字幕：故事板卡片 + 编译预览块渲染正确、未绑定条目跳过）✓ · build_index 0/0 ✓

**迁移**：无破坏性变更（全 additive；无字幕项目行为不变）。

---

## [0.33.0] — 2026-09-29

### 批次 F1：参考图/生图产物资产化（需求 A）

**背景**：三项新需求评估 18 项决策点全部获裁定（2026-09-29）；F1 = 需求 A「参考图与分镜生图资产化管理」——asset_type 分开枚举（character / product / key_shot / prop（预留））+ 资产生成门禁 + char_ / prod_ / shot_ / prop_ 命名。

**改动**：
- schema：`file_registry` 条目新增 `asset` 三键（全 optional additive）——`asset_type`（character 关键人物形象 / product 产品主体 / key_shot 关键分镜（含场景和道具）/ prop 关键道具（预留）；分开枚举、可扩展）、`asset_id`（char_ / prod_ / shot_ / prop_ 前缀）、`is_canonical`（代表图标记，每资产至多 1；角色优先级：用户原照 > 生成图）
- fields.yaml：注册 `file_registry.asset`（version_added 0.33.0）
- default.md：Phase 3.5 新增步骤 0.5「资产生成门禁」（候选清单 → 用户决策「是否生成 + 范围」）；步骤 3 补三视图资产化形式；新增 3b 产品资产图；步骤 3.5 补 `asset` 登记与 canonical 规则；Phase 6 步骤 5b 补 key_shot `asset` 键（`shot_p<panel_id>`）
- image-gen-routing.md：注入规则补产品/道具资产行；登记回写补 asset 三键
- model-compiler.md：5 槽 P4 补 canonical 道具解析；多模态引用映射补资产协议行
- reference-image-over-text.md：新增 §资产引用协议（四类资产表 + canonical 优先级 + 双轨回退解析）
- validate_state.py：新增 Phase 7 软检查 `check_asset_registry`（枚举合法性 / 前缀一致性 / canonical 唯一性；非阻塞）

**双轨兼容**：无 `asset` 键的条目按既有命名约定解析（行为与 v0.32.x 一致）；旧命名（cat_ref 等）零破坏。

**影响范围**：7 文件 +121/−9（不含本条目与版本矩阵）。

**验证**：meta-schema (Draft 2020-12) ✓ · 双项目 wes-cat 0/0、guangzhou 0/0 ✓ · fields 69 路径解析（仅设计性 `_meta_per_section`）✓ · EOL 各文件约定保持 0 MIXED ✓ · py_compile ✓ · validate_state Phase 7 冒烟 + 资产检查正例 4/4 ✓ · build_index --check --deps 0/0 ✓

**迁移**：无破坏性变更（全 additive）。

---

## [0.32.1] — 2026-09-29

### 债务清偿批次 E：Schema script 段缺口群 + 文档一致性（扫描驱动）

**背景**：v0.32.0 基线债务扫描（账本 §11.14）——8 项独立复核 + handoff 六项开放项逐项核查 + v0.31.0..v0.32.0 提交审计（12 项复核全过）后，两批获准实施（E1/E2）；README 刷新、视频侧本地通道实测、build_index G5 升级未获批准（维持现状）。

**E1 — Schema 补缺（T1 类残余缺口群）**：
- `assets/schemas/project-state.json`：
  - `script.character_bible[]` 补完整定义（character_id / name / identity{archetype, personality, background, motivation, flaw, role_arc} / voice{speech_style, pace, catchphrase, vocal_quality}）——writer.md §角色身份定义模板 + 双项目实测结构
  - `script.synopsis`、`script.scenes[].summary / emotional_curve / narrative_function` 补定义（按实测）
  - `vfx.transitions[].to_scene` → `["integer", "null"]`（收官转场无目标场景；guangzhou 旧数据 1→0 闭环）
- `metadata/fields.yaml`：新注册 4 条（synopsis / summary / emotional_curve / narrative_function；version_added=0.2.0 实证值）+ vfx.transitions 注记

**E2 — 文档一致性（7 文件 17 处）**：
- 阶段数口径统一「8 阶段 + 1 预留」6 处（default.md 标题 / CONSTITUTION 目录注释 / fast-track 2 处 / 两个 examples README）
- `narrative_structure` → `structure`（与 schema/fields.yaml/实测数据三方一致）4 处：CONSTITUTION 数据流框线 / default.md 2 处 / writer.md
- 措辞对齐 2 处：`slug/setting/summary` → `scene_title/location/summary`（default.md + CONSTITUTION 框线，框线等长保持）
- `volcano-engine-integration.md` 与 D0 实测对齐 7 处：@ 示例 → `first:URL` 形式 / flag 表 @ 标注 bug / Workaround 段补 2026-09-29 实测更新（图侧 `ref:file://D:/` 钉定、视频侧未实测）/ 裸模型名 3 处补全版本号

**未处置（未批准/维持）**：README 刷新（v0.8.1 冻结 N1）；视频侧本地通道实测；build_index G5 升级；SKILL.md 字符豁免维持（≈3,754 字符）；180 条技法相似警告维持。

**影响范围**：9 个文件（E1 2 文件 +75/−2；E2 7 文件 +19/−17；不含本条目）。

**验证（全部实测）**：meta-schema (Draft 2020-12) ✓ · 双项目 jsonschema 校验 wes-cat 0/0、guangzhou 1→0 ✓ · fields.yaml 68 路径解析（余 1 设计性 `_meta_per_section`）✓ · EOL 各文件按既有约定保持（0 MIXED）✓ · build_index --check --deps 0/0 ✓ · 残留扫描归零（README/CHANGELOG 保留项除外）✓

**迁移**：无破坏性变更（全 additive；to_scene null 为类型放宽）。

---

## [0.32.0] — 2026-09-29

### 批次 D：生图模型路由（解耦）+ 参考图直连生图 + 生图产物入编译链

**背景**：批次 C 后仍有两条断链——①参考图无法注入生图模型（分镜生图）；②生图产物（moodboard / 分镜图）无法进入编译链喂视频模型。用户裁定：**解耦**（不锁 Seedream；镜像视频侧 §模型选择 路由；先让用户选生图模型；skill 无参数的查模型文档）。

**新增**：
- `references/image-gen-routing.md`：生图模型路由与适配中枢——选择流程（镜像 model-compiler §模型选择）+ 适配章节（「适配：Seedream」✅ 2026-09-29 实测钉定；「适配：ComfyUI」📄 归纳）+ 参考图注入规则 + 未适配模型处理（读官方文档）+ 扩展指南
- Project State 顶层 `image_gen`（optional）：生图模型选择落点（`target_model` 自由字符串、不设 enum）
- `storyboard[].refs_used`（optional）：panel 生成输入的溯源
- `model_compilation.shots[].panel_id`（optional）：first_frame_ref 解析键

**修改**：
- `references/pipelines/default.md`：Phase 3.5 新增步骤 0（生图模型选择）+ 生成注入参考图 + 步骤 3.5 产物登记；Phase 3 步骤 4 改造；Phase 6 步骤 5 注入 + 新增 5b 登记（原子动作）；Phase 7 选项 C 覆盖规则；Phase 7.5 步骤 4f 解析指针；跨阶段依赖补行
- `references/model-compiler.md`：§多模态引用映射（first_frame_ref 解析规则 + first_frame / reference_image 分工澄清）+ 输入表 / 标签表 / 5 槽表更新 + 干跑清单 +2
- `scripts/validate_state.py`：Phase 7 软检查——已生成未登记的 panel → WARNING（非阻塞）
- `scripts/export_html.py`（v0.4.1）+ `assets/templates/export/script-compilation.html`：编译预览多模态引用映射扩展（首帧 / 尾帧行 + 未注册标记）
- `SKILL.md` / `CONSTITUTION.md` / `metadata/fields.yaml` / `references/media/image-gen-guide.md` / `references/downstream-integration.md`：路由入树 + 字段注册 + 交叉链接 + 版本矩阵

**D0 实测钉定（2026-09-29，Windows / arkcli v1.0.1）**：
- **通道**：`--input 'ref:file://D:/<正斜杠路径>'`（两斜杠 + 盘符）✅ 实测通过（单 / 双参考）；`@路径` 全系 ✗（invalid port，v1.0.1 未修复）；三斜杠 `file:///` ✗；`data:` ✗
- **参数**：Seedream 4.5 `--modality image` / `--size 2048x2048`（下限 ≈3.69M px）/ 多参考 ✓ / 输出固定名 `ark-gen.jpeg`（须改名）/「AI生成」水印不可去（`--watermark=false` 无效）
- **陷阱**：dry-run `validated: true` 不检验真实可跑性（以真实运行为准）；`arkcli docs *` 需 ARK_DOCS_MCP_URL（未配置）
- **成本**：2 张测试图（批准预算内）

**影响范围**：12 个文件（+325/−32，不含本条目）。

**迁移**：无破坏性变更（新字段全 optional；旧项目零迁移；first_frame 缺失仅软警告）。

---
## [0.31.0] — 2026-09-28

### 批次 C：参考图引用链 + 免版权图源 + 编译确认 + 模型选择前置

**背景**：猫游广州实测反馈（2026-06-30）与四轮审计（§七-§十一）的三大优化——参考图全链路显式引用、免版权实景图源、Phase 7.5 编译确认 + 模型选择前置。批次 A/B 债务清偿后在干净基线上实施（决策 1-11 全数落地）。

**新增**：
- `assets/schemas/project-state.json`：顶层 `file_registry`（optional）——全管线参考图注册表（file_id / local_path / role / weight / source / credit / origin_url）；`model_compilation.file_registry` 保留为旧路径（双轨读取兼容）
- `assets/templates/export/script-compilation.html`：编译预览确认页模板（独立 HTML，方案 A）
- `references/free-image-sources.md`：免版权图源指南——搜索降级链（Wikimedia Commons 免 key → Unsplash/Pexels/Pixabay 会话级 key → 兜底提示用户补充）+ 来源标注 + 下载本地化纪律
- `references/reference-image-over-text.md`：参考图引用链权威源（registry 迁入 + 新增「全管线执行纪律」节：逐 Phase 规则 + 编译器检测规则）

**修改**：
- `references/pipelines/default.md`：Phase 7.5 步骤 7-8 改造（导出编译预览 HTML → 用户二次确认）；Phase 7 子步骤 6.5（模型选择前置）；Phase 6 步骤 4.5（实景参考图获取，可选）；Phase 1 步骤 4c（参考照片登记）；`--mode` 旗标修正（→ `--storyboard` / `--literary`）；双 "3." 编号修正
- `references/model-compiler.md`：§模型选择（编译前置）章节 + file_registry 双轨解析 + 输入表补行
- `references/roles/{art-director,director,dp}.md`：参考图引用纪律（步骤 0 / Vision「参考照片」字段 / DP 不重述参考图内容）
- `scripts/export_html.py`：`--compilation` 编译预览导出（v0.4.0）+ 模板引擎条件块修复（each 内嵌套 `{{#if}}` 与顶层 if/else——storyboard / literary 导出同受益：标记泄漏与失效条件块消除）
- `scripts/validate_state.py`：Phase 3 WARNING——file_registry 含角色参考图（weight≥0.8）但 characters 未引用（非 BLOCKING，决策 4/B）
- `SKILL.md`：管线描述四点更新（file_registry / 实景图源 / 模型选择 / 编译预览导出）。注：按用户 2026-09-28 指示不再强制 ≤3,000 字符（效果优先），本版净 +174（G4 处置更新）
- `metadata/fields.yaml`：顶层 file_registry 注册 + 旧行双轨标注
- `CONSTITUTION.md`：目录布局补录 3 项（script-compilation / free-image-sources / reference-image-over-text）

**影响范围**：14 个文件（+685/−38，不含本条目）。全部为 additive / 缺陷修复类变更。

**迁移**：无破坏性变更。file_registry 双轨读取兼容（旧项目 `model_compilation.file_registry` 零迁移；P0#9 迁移脚本不纳入）；旧命名 deprecated 双轨声明维持。

---
## [0.30.4] — 2026-09-28

### Schema 还债收尾 + 治理残余清理 — 补记批次 A · 小修 N2-N5 · N6 对齐 · 布局补录

**背景**：四轮审计确认 schema 与代码/模板/门禁三层失配、目录布局与磁盘现状漂移、旧命名残留于 7 个角色/管线文档。批次 A（`9cdc96c`）已补 5 处定义但未入本日志；本版完成全部剩余还债并统一补记。

**补记（批次 A，9cdc96c）**：
- `assets/schemas/project-state.json`：补 5 处定义——`director_notes.has_characters`（三态 bool/null）、`visual_dev.style_direction`、`palette[].visual_cause` + `visual_dev.visual_cause`（双写兼容）、`scene_composition`（完整子树）、`world_building`（宽容定义）
- `CONSTITUTION.md`：数据流图命名对齐 + 旧命名 deprecated 声明
- `metadata/fields.yaml`：注册 3 条（has_characters / style_direction / palette[].visual_cause）

**修改（本版）**：
- `assets/schemas/project-state.json`：`characters[]` 补 rich 结构（character_id / visual_profile / wardrobe / props / silhouette / generation_notes；visual_profile 支持单角色 object 与群体 array 双形态）；`palette[]` 补场景级结构（scene_id / scene_title / color_temp / mood / 嵌套 palette / rationale / reference）——swatch 与场景级双风格并存
- 旧命名全仓统一（31 处 / 25 行 / 7 文件）：`color_palette→palette`、`mood_references→style_refs`、`character_design→characters`（4 处 `wardrobe.color_palette` 子字段保留）
- `scripts/prompt_assembler.py`：`core_props` 死读修复——读数、输出键名、fallback 模板全统一为 `key_props`（两实测项目冒烟验证通过）
- `CONSTITUTION.md`：目录布局补录 10 项（scripts/validate_state.py、metadata/phase_gates.yaml、README.md、references/meta/、cover-design-guide、downstream-integration、model-compiler、volcano-engine-integration、media/case-study-workflow、cases/assets）；car-commercial 悬空引用占位符化
- `references/downstream-integration.md`：补 volcano-engine-integration 入链（补上缺失入链）
- `metadata/fields.yaml`：palette/characters 描述更新（双风格标注）+ 删除未维护统计块

**影响范围**：13 个文件（+118/−48，不含本条目）。schema 为 additive 双形态定义，其余为文档/注释级改动。

**迁移**：无破坏性变更。旧命名保留双轨读取兼容（deprecated）；`key_props` 输出契约经全仓扫描确认无消费者破坏。

---

## [0.30.3] — 2026-06-30

### 封面生成下游集成 — 补齐交叉引用与触发时机声明

**背景**：封面生成（cover-design-guide）缺少触发时机、数据来源与费用属性的显式声明，下游集成文档未标注零费用。

**修改**：
- `references/cover-design-guide.md`：文件头更新——调用时机（Phase 7 确认门禁通过后步骤 7，用户显式选择生成）、数据来源（`project.*` / `visual_dev.*` / `storyboard[]`，Phase 7 确认时就绪）、不依赖 `model_compilation`（Phase 7.5）
- `references/downstream-integration.md`：封面设计节增加触发时机说明 + 零费用标注
- `references/pipelines/default.md`：Phase 7 步骤 7 封面选项增加「建议发布前生成」上下文提示
- `SKILL.md`：版本 0.30.2→0.30.3

**影响范围**：4 个文件（+10/−4），纯文档声明补充，无行为变化。

**迁移**：无破坏性变更。

---

## [0.30.2] — 2026-06-30

### Phase 7 导出顺序修复 — 导出移到确认门禁之后

**背景**：导出步骤（分镜技术表 Excel / 文学剧本 HTML）原先位于 Phase 7 确认门禁之前（步骤 4），且未显式询问导出格式。

**修改**：
- `references/pipelines/default.md`：导出步骤从确认门禁前移到确认通过后（步骤 4→步骤 7）；显式询问用户选择导出格式（分镜技术表 Excel / 文学剧本 HTML / 视频封面）；HTML storyboard 已在门禁中生成，不重复导出；步骤编号全链更新（门禁 4→5→6→7 导出→8 Phase 7.5）
- `SKILL.md`：版本 0.30.1→0.30.2
- `CONSTITUTION.md`：版本号同步

**影响范围**：3 个文件（+30/−12），导出时机与询问流程变更（随管线执行生效）。

**迁移**：无破坏性变更。

---

## [0.30.1] — 2026-06-29

### Phase 6/7 确认门禁 + Phase 8 预留

**背景**：Phase 6 image_gen 调用为被动「可选」，用户可能错过；Phase 7 缺少确认关卡直接编译；编译后缺乏下游工具引导。

**宪法审计**：三项全票通过（5/5 原则）。Phase 8 未建设仅预留。

**修改**：
- `references/pipelines/default.md`：
  - Phase 6 步骤 5：从「可选调用 image_gen」→ 显式交互询问用户，含跳过后的回退提示
  - Phase 7 步骤 5-7：新增 HTML storyboard 确认门禁——唯一最终确认关卡。四选项（确认/就地修改/定向重生成/完整回退）+ 30s 默认通过
  - 新增 Phase 8 预留（下游工具引导，仅引导不执行，4 条建设约束）
  - 阶段总览图 / 角色矩阵 / Loop 规则 / 跨阶段依赖同步更新
- `SKILL.md`：管线描述「8 阶段 + 1 预留」，版本 0.30.0→0.30.1
- `CONSTITUTION.md`：版本号同步

**信任链**：用户确认的 HTML storyboard 中的参考图 → model_compilation 中的 file_id → Seedance 使用的图。

**影响范围**：0 个角色文件、0 个脚本文件。Phase 8 未建设。

**迁移**：无破坏性变更。

---

## [0.30.0] — 2026-06-29

### Phase 7.5 模型编译层 — 新增 Model Compiler

**背景**：Seedance 2.0 4K 实测验证——Creative Package（给人读的）和模型调用指令（给模型消费的）之间存在格式鸿沟。六段式 prompt 编译、5 槽分配、Files API file_id 管理、arkcli --extra-body 构造等操作每次都要手动完成，缺乏系统化机制。

**宪法审计**：五原则全票通过（见 `references/model-compiler.md` §边界声明）。编译器为只读消费者，不修改上游数据，不执行网络请求。

**新增**：
- `references/model-compiler.md`（新建，~500 行）：编译器角色文件。含通用编译流程、六段式 prompt 模板、双层术语翻译表、三套 5 槽分配策略（character/product/graphic）、稀疏输入处理、Narrative Anchor 保留规则、质量标记（GOOD/DEGRADED/INSUFFICIENT）、干跑验证清单、Seedance 2.0 适配章节、扩展指南
- `assets/schemas/project-state.json`：新增 `model_compilation` 字段（含 `file_registry` / `shots[]` / `shot_chain`）+ `$defs.trace_entry`
- `references/pipelines/default.md`：新增完整 Phase 7.5 阶段定义（触发条件、操作序列、审核规则）；角色激活矩阵新增 Model Compiler 列；跨阶段依赖新增一行

**修改**：
- `SKILL.md`：管线描述 7→8 阶段，版本号 0.29.0→0.30.0
- `CONSTITUTION.md`：数据流图新增 Phase 7.5 框，版本号同步
- `metadata/fields.yaml`：注册 `model_compilation` 及其 4 个子字段
- `references/volcano-engine-integration.md`：Muse Video 工作流图新增 Phase 7.5 编译层

**删除**：
- `references/seedance-model-compiler.md`：内容已完全吸收到 `model-compiler.md`

**决策记录**（5/5 全票通过）：
1. Fast-Track 不纳入 Phase 7.5（编译层仅 default pipeline）
2. prompt_trace 存主 JSON（MVP 阶段可追溯性优先）
3. Phase 7 确认后自动进入编译
4. INSUFFICIENT 质量级别暂停等用户确认
5. seedance-model-compiler.md 直接删除

**影响范围**：0 个现有角色文件受影响。Fast-Track 管线不受影响。已有项目向后兼容（`model_compilation` 字段 optional）。

**迁移**：无破坏性变更。现有项目跳过 Phase 7.5 即可。

---
