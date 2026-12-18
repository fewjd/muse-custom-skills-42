# Changelog 归档 — v0.16.0 至 v0.29.0（原文）

> 2026-12-16 从 `CHANGELOG.md` 原样移出的完整条目（动机、文件清单、验证记录、迁移说明）。
> 条目记录的是各版本当时的状态，其中已被后续版本推翻的说法（旧文件名、旧上限、旧结论）仍保留原样；与 `CHANGELOG.md` 浓缩版或较新版本冲突时，以浓缩版和较新版本为准。
> 日常查当前行为与兼容规则先读 `CHANGELOG.md`；需要某版的完整细节时再打开本文件。不要往本文件加新条目——新版本写进 `CHANGELOG.md`。

---

## [0.29.0] — 2026-06-29

### AD 角色文件 — CHAI 反主观化规则 (commit 048812d)

**背景**：OpenMontage 架构分析发现其 Anti-Subjective Rule（CMU/Harvard CHAI 研究）——情绪形容词不约束像素，应替换为视觉原因参数。

**修改**：
- `references/roles/art-director.md`：
  - 色调方案模板新增 `visual_cause` 字段，将情绪标签翻译为具体视觉参数（光的方向/色温/强度/大气效果），供 DP 和下游模型编译器直接消费
  - 色调生成算法增加 Step 3b：情绪标签→视觉原因翻译→写入 visual_cause
  - Agent Prompt「你不得」列表新增：禁止只用情绪形容词而不给视觉原因参数

**设计边界**：AD 保留「情绪→颜色」的抽象层级，visual_cause 为附加字段不替代 mood。完整词汇表（visual-vocabulary.md）留给 Phase 7.5 编译器开发时统一建立。

### Phase 3.5 风格定样 — 条件性子阶段 (commit 45e7546)

**背景**：OpenMontage Sample-First 协议——phase 3 产出文字，用户 phase 6 才看到画面。如果风格跑偏，phase 4-5 白做。

**修改**：
- `references/pipelines/default.md`：Phase 3 和 Phase 4 之间新增 Phase 3.5 条件性子阶段——2-3 张场景 moodboard + 每角色 1-2 张概念图，用户看图确认后锁定风格
- `SKILL.md`：管线描述拆为「Phase 3 文字 + Phase 3.5 定样」

### CONSTITUTION 数据流图修正 — 实际管线同步 (commit 99ec965)

**背景**：CON 数据流图自 v0.28.0 未更新，与实际 default.md 不一致（Phase 2-3 标注为并行但实际串行；Phase 4-5 合并但实际分开；缺少 Phase 3.5 和 Phase 5）。

**修改**：
- `CONSTITUTION.md`：数据流图全量重写为 8 阶段独立展开；规则 4「并行阶段」→「串行阶段+Phase 4 内链」；新增规则 5 Phase 3.5 条件性
- `SKILL.md`：版本号 0.28.0 → 0.29.0

### SKILL.md 瘦身 — 回归 ≤3,000 字符路由器 (commits f0e029d + d5e4172)

**背景**：SKILL.md body 4,010 chars，超出宪法限额 34%。案例引用/下游对接/INDEX自动化/禁止事项/产出验证段是参考资料寄居在路由文件中。

**修改**：
- `SKILL.md`：4,010 → 2,664 chars（-34%）——5 个段缩为 1 行指针；禁止事项搬入 CON
- `references/downstream-integration.md`（新建）：合成/视频/图片/音频/封面 5 类下游工具 + 选择指南
- `references/meta/verification-checklist.md`（新建）：CRITICAL/SUGGESTION/NITPICK 三级交付验证清单
- `CONSTITUTION.md`：Forbidden Patterns 7→12 条（含从 SKILL.md 迁入的 5 条 + 新增 2 轮上限）
- `references/pipelines/default.md`：Phase 7 操作序列显式引用 verification-checklist.md（对抗式审查修复）

### 审核严重度分类 — Director REVISE 三级标注 (commit 5923576)

**背景**：OpenMontage Reviewer Protocol — 当前 Director REVISE 不分轻重，逗号问题和色调全错消耗同等的 loop 配额。

**修改**：
- `references/roles/director.md`：
  - 新增 §审核严重度级别：CRITICAL（阻塞性）/ SUGGESTION（质量性）/ NITPICK（打磨性）
  - CRITICAL 2 轮后未修复 → REJECT；SUGGESTION 2 轮后未修复 → APPROVE with conditions
  - NITPICK 不消耗 loop 配额——仅有 NITPICK 时直接 APPROVE
  - REVISE 话术模板 + Agent Prompt 同步更新（finding 前加 `[严重度]` 标签）
- `references/pipelines/default.md`：Loop 规则速查表新增「NITPICK 不消耗 loop」

## [0.28.0] — 2026-06-18

### 维护修复 — CONSTITUTION.md 版本号对齐 + 死链接修复 (2026-06-19)

**背景**：build_index.py --check --deps 发现 1 个死链接；CONSTITUTION.md 版本号停留在 v0.27.1，与 SKILL.md/CHANGELOG 的 v0.28.0 不一致。

**修改**：
- `CONSTITUTION.md`：版本号 v0.27.1 → v0.28.0，补全 v0.28.0 变更摘要
- `references/batch-index-update.md`：从 skill registry 迁入解除死链接 → 独有内容（模糊匹配陷阱）吸收到 `case-study-workflow.md` → 文件删除
- `references/media/case-study-workflow.md`：瘦身 433→233 行（-46%），砍掉 INDEX.md 手动编辑历史内容（行号污染/批量 patch/管道一致性/AppData 同步等 200 行），重写文件头部明确运行时定位；保留视频获取分析 + 案例候选工具
- 验证：`build_index.py --check --deps` → 0 errors, 0 dead links ✓

### 参考视频拆解管线（Phase 1 步骤 2.5）— 完整闭环

**背景**：用户提供参考视频（本地文件 / 可下载 URL）要求复刻时，缺乏从视频到技法摘要的结构化拆解流程。

**修改**：
- `SKILL.md` 路由树：新增「用户提供参考视频」分支，位置在案例匹配分支之前
- `default.md` Phase 1：插入步骤 2.5（a→e），含视频获取/预处理/逐镜头拆解/拉片表校准/聚合确认
- 聚合维度 6 个（条件性）：narrative / cinematography / color+scene / character / sound / vfx
- 附加稀疏镜头索引（`shot_index[]`）：3-5 个关键参考帧时间码，角色按需 `ffmpeg -ss` 抽帧（**已删除**，见下方「全角色消费映射复核」）
- 错误处理：下载失败告警+问替代方案，不降级不猜测

### 案例拉片层（Pull-Sheet Appendix）— 高质量案例深层录入

**背景**：用户认定的高质量案例需要逐镜头技术参数 + 分镜图，供精确复刻时角色按需消费。

**修改**：
- `_TEMPLATE.md`：新增 §拉片附录 骨架（场景分组总览表 + 6 角色分段 + 分镜精选帧模板）
- `SKILL.md` 案例引用段：加拉片附录入口
- 新建 `references/cases/assets/` 目录（分镜图存储）
- 总览表按场景分组（方案 B），列名与拆解管线 2.5b 字段一致

### LJZ-COFFEE 首个拉片附录 — 完整实施

**背景**：首个高质量案例拉片附录实施。video_analyze 两遍交叉对比 + ffmpeg 逐镜头抽帧（14 张）+ vision_analyze 逐张内容-描述匹配。vision_analyze 发现 6 处 video_analyze 识别错误（地标/运镜/建筑），已在拉片表中标注修正。

**修改**：
- `references/cases/LJZ-COFFEE.md`：新增 §拉片附录（镜头序列总览 + 6 角色分段 + 分镜精选帧 + 消费映射速查），约 180 行，含 14 镜头的完整技术参数
- `references/cases/assets/LJZ-COFFEE/frame_*.jpg`：14 张逐镜头关键帧
- 校准流程固化：先拉片表→用户确认→再批量抽帧→vision_analyze 逐张验证（避免了此前 video_analyze 时间码偏差导致的内容-描述错位问题）
- `_TEMPLATE.md` §拉片附录：基于 LJZ-COFFEE 实战经验大幅更新——总览表表格+分镜图内嵌，6角色分段细化（叙事节奏表格/镜头语言5子项/色调场景7列表/角色设计表格/音效置信度列/特效密度曲线），新增消费映射速查
- 总览表格式迭代：列表→表格+分镜图内嵌（2次修正），移除表格下方备注块（纠正信息用★标注入单元格）

**vision_analyze 纠正项**（6 处）：
- 镜头 1 运镜：固定→缓推（透视汇聚线+浅景深确认）
- 镜头 5 背景：上海大剧院→飞碟形建筑（梅赛德斯-奔驰文化中心风格）
- 镜头 8 地标：陆家嘴环形天桥→独立粉锤（Tamper）形透明装置
- 镜头 10 背景：上海博物馆→白色现代主义立方建筑+外滩建筑群
- 镜头 9 装置：摩卡壶→咖啡机手柄（Portafilter），手柄=透明小人通道
- 镜头 6 运镜：固定→跟拍（背景 motion blur 确认）

### 全角色消费映射复核 + 拆解管线模板化

**背景**：LJZ-COFFEE 拉片附录实施后，发现 `_TEMPLATE.md` 的消费映射速查表存在系统性窄化——AD 只列了「色谱采样」、Writer/DP/Sound 漏了 §角色设计序列。同时 `pull-sheet-layer-design.md` 作为早期设计文档，内容已全部被 `pull-sheet-implementation.md` + `_TEMPLATE.md` 覆盖，且其消费映射表是漂移源头之一。

**修改**：
- `_TEMPLATE.md` §消费映射速查：全角色复核——Writer 加 §角色设计序列 / DP 加 §角色设计序列 / AD 展开为色调+空间+道具+材质+光源+角色 / Sound 加 §角色设计序列 / VFX 加类型+时机+密度曲线
- `default.md` §2.5b：拉片表列名内联替换为显式引用 `_TEMPLATE.md` §拉片附录 镜头序列总览（与案例库同构）；增加 `ffmpeg` 逐镜头抽帧（与案例库完全对齐，角色无需再按需 `ffmpeg -ss`）
- `default.md` §2.5d/e：删除稀疏镜头索引（`shot_index[]`）。拉片表已入 Project State，角色直接从拉片表时间码按需抽帧，无需额外维护 3-5 帧预精选索引
- `LJZ-COFFEE.md` §消费映射速查：对齐修正后模板（全角色补 §角色设计序列，AD 展开为 6 项，帧用途具体到技法要点）
- `pull-sheet-layer-design.md`：**删除**。设计文档，不在运行时路径上，内容已被后续文件完全覆盖
- `pull-sheet-implementation.md`：**删除**。校准工作流+格式合规已覆盖于 `_TEMPLATE.md`，`_TEMPLATE.md` 和 `LJZ-COFFEE.md` 中的引用同步移除
- `skill_manage` 同步删除 AppData skill registry 中的副本

### 架构迁移

- `references/media/case-study-workflow.md`：从 AppData 副本迁入工作区（宪法 §Directory Layout 已预留 `media/` 为跨角色媒体知识）
- `default.md` 步骤 2.5a 引用路径更新为 `references/media/case-study-workflow.md`

### PUDONG-CAT 拉片附录 — 第二个完整拉片案例

**背景**：用户指定 PUDONG-CAT（橘猫篇·303行技法层完整）补充逐镜头拉片分析。视频 80.9s, H.264 1080p 22MB。video_analyze ×2 + ffmpeg 28帧抽帧 + vision_analyze 逐张验证。vision_analyze 发现 9/28 处 video_analyze 识别错误（32%误识率），包括3处地标完全误认（迪士尼城堡/上海天文馆/Art Deco塔楼被误识为透明走廊/梅赛德斯中心/中华艺术宫）。

**修改**：
- `references/cases/PUDONG-CAT.md`：新增 §拉片附录（13组场景/28镜头/28分镜帧），约 340 行，含完整技术参数+9处vision纠正标注
- `references/cases/assets/PUDONG-CAT/frame_*.jpg`：28 张逐镜头关键帧
- 拉片表按 `_TEMPLATE.md` §拉片附录 标准格式

**vision_analyze 纠正项**（9 处）：
- 镜头 3 地面文字：有"PUDONG SHANGHAI"→无文字，仅东方明珠投影
- 镜头 5 空间：电梯内→电梯厅（门外有呼梯按钮）
- 镜头 8 建筑：透明走廊→上海迪士尼奇幻童话城堡
- 镜头 9 建筑：梅赛德斯奔驰文化中心→上海天文馆（三体结构）
- 镜头 10 建筑+姿态：中华艺术宫+猫站立→Art Deco塔楼+猫挂降落伞漂浮
- 镜头 16 格式：四分屏四国美食→单帧全俯视红烧肉+米饭
- 镜头 19 动作+元素：猫吹蒲公英+右侧有飞鸟→猫爪按压蒲公英，无飞鸟
- 镜头 23 色调定性：全片暖色最高潮→冷色调主导（夜空深蓝#050A15占70%+面积）
- 镜头 25 内容：双圆孔租房面试→猫眼虹膜超近特写（木纹视觉错觉）

### 绑定

- 拆解管线和拉片层分镜图：拆解管线逐镜头抽帧（与案例库同构，default.md §2.5b），案例库预抽+内嵌

---

## [0.27.1] — 2026-06-18

### Director 门控角色专项审核覆盖

**背景**：v0.27.0 全链路审计发现 Director 在 4 个门控点（Phase 2/3/4/5）缺乏角色专项审核指令。通用 APPROVE 条件不覆盖 identity 具体性/voice 可翻译性，存在系统性盲区。

**修改**：
- `director.md` Agent Prompt「你必须」：新增角色专项质量检查清单（4 个 Phase 各 1 条）
- `director.md` Agent Prompt「你不得」：新增「character_bible identity 泛化时不得 approve Phase 2」
- `default.md` Phase 2/3/4/5 审核节点：各追加 1 行角色专项检查提示

### 其他

- 新增 `audit-handoff-v0.27.0.md`：全链路审计 handoff 文件

---

## [0.27.0] — 2026-06-18

### 方案 A — 角色身份层（character_bible）跨角色闭环

**背景**：`visual_dev.character_design[]` 只有视觉维度（visual_profile + wardrobe）。角色身份（性格/背景/动机/说话方式）不存在于任何结构化数据源。Writer P4、DP P4、Sound P5 各自从 visual_profile 逆推身份，产生不一致风险。根源在 Phase 2 Writer 产出场景时提到了角色但没有定义角色是谁——AD 在信息真空里做视觉设计。

**方案**：Phase 2 Writer 新增产出 `script.character_bible[]`（identity + voice），AD P3 将其翻译为视觉，Writer P4 + Sound P5 以 character_bible 为权威源而非逆推 visual_profile。

**修改文件**：

| # | 文件 | 改动类型 | 核心变化 |
|---|------|---------|---------|
| **1** | `metadata/fields.yaml` | 新增 | `script.character_bible` 字段，affected_roles=[writer, art-director, sound-designer]，phases=[2,3,4,5] |
| **2** | `writer.md` §宪法约束 | 修正 | 区分 P2/P4 角色：P2 读 vision→产出 character_bible，P4 读 character_bible+character_design |
| **3** | `writer.md` §角色身份定义 | 新增 | identity 模板（archetype/personality/background/motivation/flaw/role_arc）+ voice 模板 + 字段消费关系表 |
| **4** | `writer.md` Agent Prompt | 修正 | P2 加 character_bible 产出指令；P4 消费从 character_design[] 改为 character_bible[].voice + character_design[] |
| **5** | `art-director.md` §宪法约束 | 修正 | 追齐 Phase 3 实际输入：加 script.logline + script.scenes[] + character_bible[] |
| **6** | `art-director.md` §角色视觉翻译 | 新增 | identity→visual_profile 映射表 + identity→wardrobe 映射规则 + 应用规则 |
| **7** | `art-director.md` Agent Prompt | 修正 | 角色消费从「盲填 checklist」改为「读 character_bible → §映射表翻译 → 填 checklist」 |
| **8** | `sound-designer.md` §宪法约束 | 修正 | 加读 script.character_bible[] |
| **9** | `sound-designer.md` §角色声音签名 | 扩充 | 新增 character_bible.voice→声音签名映射（权威源）；visual_profile 降为辅助维度（仅步音 Foley） |
| **10** | `sound-designer.md` Agent Prompt | 修正 | 消费从 character_design[] 改为 character_bible[].voice + character_design[] |
| **11** | `default.md` Phase 2/3 | 同步 | Phase 2 产出表加 character_bible[]；Phase 3 输入表加 character_bible[]；Phase 2 操作序列加 2b 步骤 |
| **12** | `scripts/prompt_assembler.py` | 新增 | expand_each 支持 script.character_bible |
| **13** | `writer.md` §角色驱动对白 | 修正 | 技法段触发行从 `visual_dev.character_design[]` 改为 `character_bible[].voice + character_design[]`——与 Agent Prompt L266 对齐 |

### 拆解管线聚合维度扩展 — 5→6 维度（条件性）

**背景**：v0.27.0 完成角色消费全链路闭合后，拆解管线步骤 2.5d 的聚合维度暴露出两个缺口：① 缺角色维度（character）—— Writer P2 产 character_bible、Art Director P3 做 character_design、DP P4 和 Sound P5 也消费角色数据；② color 维度命名太窄——Art Director 现在管色调+场景搭建。

**修改文件**：

| # | 文件 | 改动 | 核心变化 |
|---|------|------|---------|
| **14** | `default.md` Phase 1 步骤 2.5b+d | 修正 | 2.5b 拉片表字段 `7→9`（调色→色调+场景、+角色、+特效）；2.5d 聚合维度 `5→6`：`narrative / cinematography / color+scene / character（如有角色） / sound / vfx`。拉片表字段与聚合维度形成 1:1 映射 |
| **15** | `video-deconstruction-pipeline.md` | 同步 | 拉片表字段 + 聚合维度对齐 default.md；`color+scene_composition`→`color+scene` 统一命名 |
| **16** | `pull-sheet-layer-design.md` 实施要点 #6 | 更新 | 标记已完成，记录新维度列表和角色条件性提取逻辑 |

---

## [0.26.3] — 2026-06-18

### P0 修正 + P1 — 角色消费全链路闭合（技法下沉架构版）

**背景**：v0.26.2 的 P0 在 Writer/DP Agent Prompt 中嵌入了角色消费的 HOW 细节（如「高瘦→低角度」「哑光→柔光」），违反了 `skill-maintenance.md` 陷阱 4b 的设计规则——Agent Prompt 应只声明 WHAT（读什么、参考哪节），HOW 细节应下沉到技法库子节。同时 P1（Sound Designer 角色消费 + has_characters 管线结构化）尚未执行。

**方案**：从 `fields.yaml` 元数据修正出发，按 `skill-maintenance.md §四` 标准顺序执行全链路修正。

**修改文件**：

| # | 文件 | 改动类型 | 核心变化 |
|---|------|---------|---------|
| **1** | `metadata/fields.yaml` | 修正 | `visual_dev.characters` → `affected_roles` 加 dp+sound-designer，`affected_phases` 加 5；sound-designer 统计 7→8 |
| **2** | `writer.md` §宪法约束 | 修正 | 读列表显式加 `visual_dev.character_design[]`（如有角色） |
| **3** | `writer.md` §对白技巧 | 新增 | §角色驱动对白（年龄/性格/背景→对白映射表 + 应用规则） |
| **4** | `writer.md` Agent prompt | 瘦身 | 角色消费 4 行 HOW 细节 → 1 行引用 `§角色驱动对白` |
| **5** | `dp.md` §宪法约束 | 修正 | `visual_dev.*` 显式列出 `character_design[]` |
| **6** | `dp.md` §灯光方案 | 新增 | §角色材质与灯光（哑光/亮面/透明/深色→灯光策略） |
| **7** | `dp.md` §构图 | 新增 | §角色体型与构图角度（体型→构图 + 标志物→特写时机） |
| **8** | `dp.md` Agent prompt | 瘦身 | 角色消费 5 行 HOW 细节 → 1 行引用两技法段 |
| **9** | `sound-designer.md` §宪法约束 | 修正 | `visual_dev.*` 显式列出 `character_design[]` |
| **10** | `sound-designer.md` §音效体系 | 新增 | §角色声音签名设计（性格/年龄/体型/口头禅→声音映射表） |
| **11** | `sound-designer.md` Agent prompt | 重写 | +场景地点 ambience + 角色消费 1 行引用 + 声音同质化禁止 |
| **12** | `default.md` Phase 1 | 新增 | 产出表加 `director_notes.has_characters`（bool/null）；操作序列加提取步骤 4b |
| — | `director.md` | 未修改 | vision 模板已有「角色需求」字段，Agent prompt 保持 5 条干净 |

**架构决策**：
- 角色消费 HOW 细节从 Agent Prompt 移除，下沉到各 role doc 技法库子节（§角色驱动对白 / §角色材质与灯光 / §角色体型与构图角度 / §角色声音签名设计）
- `has_characters` 由管线（default.md Phase 1）提取，不污染 Director Agent Prompt
- 修正从 `fields.yaml` 元数据开始（声明消费者），而非从 Agent Prompt 打补丁

**上游**：v0.26.2（P0：Writer/DP Agent Prompt 场景地点+角色消费初始版）
**下游**：Writer Phase 4（对白）、DP Phase 4（镜头/灯光）、Sound Designer Phase 5（声音签名）
**迁移**：无破坏性变更。技法段为新增内容，Agent Prompt 瘦身不改变行为语义。

---

## [0.26.2] — 2026-06-18

### P0 — Writer/DP Agent Prompt 场景地点+角色消费；Director Vision 模板新增核心场景/地点

**背景**：当前 Director Vision 模板无「在哪拍」字段。下游 Writer/DP 各自猜测场景，导致对白缺乏空间语境、灯光缺乏真实光源动机。角色同理——Director 说「有角色」→ Art Director 产出角色设计 → 但 Writer/DP 的 Agent Prompt 里没有消费角色设计的指令。

**方案**：三文件联动，构建完整的「场景地点 → 角色 → 下游消费」逻辑链。

| # | 文件 | 改动类型 | 核心变化 |
|---|------|---------|---------|
| **P0-1** | `writer.md` §Agent 注入 Prompt | 替换 | 「你必须」7→9 条（+场景地点消费、+角色对白风格匹配含年龄/性格/背景三维）；「你不得」4→5 条（+角色语气一致性反约束） |
| **P0-2** | `dp.md` §Agent 注入 Prompt | 替换 | 「你必须」7→9 条（+场景地点→光源动机、+角色 visual_profile/wardrobe 四维消费）；「你不得」4→5 条（+忽略角色体型特征禁止项） |
| **P0-3** | `director.md` §Vision 模板 | 插入 | 新增「核心场景/地点」段落（场景数量预估 + 场景 N 地点/氛围 + 场景约束），插入在「核心信息」与「风格参考」之间 |

**设计原则**：
```
Director P1: "在哪拍" → 核心场景/地点
  ├─→ Writer: 场景地点 → 对白语境（咖啡厅=近距离私密，太空站=空旷紧迫）
  ├─→ DP:     场景地点 → 可用光源类型（室内/户外/太空）
  └─→ Art Director: 地点锚点 → 空间布局真实依据

Director P1: "有角色" → Art Director 产出 visual_dev
  ├─→ Writer: 年龄/性格/背景 → 对白风格匹配
  └─→ DP:    visual_profile/wardrobe → 构图角度/特写时机/灯光色温
```

**上游**：无（三个角色均可独立读取 director_notes.vision）
**下游**：Writer Phase 2/4（对白生成）、DP Phase 4（镜头/灯光方案）
**迁移**：无破坏性变更。新增字段不改变现有 Agent 行为，仅增强约束精度。

### CHANGELOG 补录 — v0.26.1 场景文档视觉策略参数

- 补录 commit `e090718`（4 scene docs + _TEMPLATE 补全 Art Director 视觉策略参数）到 v0.26.1 条目，原 CHANGELOG 仅记录了 art-director.md / default.md / fields.yaml 而遗漏场景文档变更。

---

## [0.26.1] — 2026-06-18

### Art Director 职责扩展 — 通用场景搭建（scene_composition）

**背景**：Phase 3 Art Director 产出色调/风格/情绪/人物/world_building，但 world_building 限定 sci-fi 场景。场景搭建（空间布局/核心道具/视觉重心）没有通用归属，散落在 Writer/DP 之间。

**方案**：新增 `visual_dev.scene_composition[]` 作为 Phase 3 通用产出——Art Director 为每个场景定义前/中/远景布局、核心道具、视觉重心和深度策略。不限场景类型，sci-fi 项目的 world_building 在其上叠加。

**变更概要**：

| 类别 | 变更 |
|------|------|
| **art-director.md** | 职责表 + 新增 §场景搭建模板（JSON 模板 + 决策树 + 视觉重心优先级 + AD/DP 分工）；§世界观标注为叠加层；常见错误 + Agent prompt 更新 |
| **default.md** | Phase 3 产出字段 + 操作序列步骤 3b；Phase 6 分镜消费点提及 scene_composition |
| **fields.yaml** | 注册 `visual_dev.scene_composition` + `visual_dev.world_building`（补此前缺失条目） |

**上游**：无（Phase 3 新增产出）
**下游**：DP（构图焦点）、Phase 6 分镜（panel.art_direction）、Phase 7 组装（prompt_assembler 后续追加）
**迁移**：无破坏性变更。现有 Project State JSON 无 scene_composition 字段，工具按空数组处理。

### 场景文档视觉策略参数补全

**背景**：Art Director Phase 3 新增 `scene_composition` 产出需要各场景类型提供配套的视觉策略参数（空间布局/深度策略/核心道具/色彩策略/材质方向/视觉重心优先级/空间情绪），供 Writer/DP/Sound Designer 按场景类型加载消费。

| 文件 | 变更 |
|------|------|
| `scenes/sci-fi.md` | 新增 §视觉策略 子节（空间布局/深度策略/核心道具/色彩策略/材质方向/视觉重心优先级/空间情绪） |
| `scenes/studio-ad.md` | 新增 §视觉策略 子节（同上 7 维） |
| `scenes/product-demo.md` | 新增 §视觉策略 子节（同上 7 维） |
| `scenes/logo-animation.md` | 新增 §视觉策略 子节（同上 7 维） |
| `scenes/_TEMPLATE.md` | 新增视觉策略模板 + Agent 使用说明补 AD Phase 3 加载指令 |

**上游**：Phase 3 Art Director scene_composition 产出
**下游**：Writer/DP/Sound Designer 按场景类型加载角色参数时同步消费视觉策略
**迁移**：无破坏性变更。现有 Project State JSON 无视觉策略字段，工具按空处理。

### P1 收尾 — scene_composition 下游消费补全（7 点）

| # | 消费点 | 变更 |
|---|--------|------|
| 1 | `default.md` Phase 3 step 1 | `色调规则 + 风格库` → `色调规则 + 风格库 + 场景搭建模板` |
| 2 | `fast-track.md` 阶段A 产出 | `（色调+风格）` → `（色调+风格+场景搭建）` |
| 3 | `phase_gates.yaml` Phase 4 warn_if_empty | 新增 `- visual_dev.scene_composition` |
| 4 | `prompt_assembler.py` fill_template() | 新增 `expand_each` for `visual_dev.scene_composition` + `visual_dev.world_building` |
| 4b | `prompt_assembler.py` _fallback_template() | 新增 §Visual Development（Scene Composition + World Building）渲染段 |
| 5 | `dp.md` §角色定位 | 输入说明：Art Director 产出 → 含 scene_composition（视觉重心 → 构图决策） |
| 5b | `dp.md` §构图决策树 | 前置消费引用：先读取 scene_composition 视觉重心/空间布局，构图在其上叠加 |
| 6 | `scenes/sci-fi.md` §世界观规则模板 | 标注 scene_composition 是基础层，sci-fi 科技规则在其上叠加 |
| 7 | `prompt_assembler.py` build_hyperframes_config() | scenes_cfg 新增 `spatial_layout/core_props/visual_focus/depth_strategy` 字段，通过 scene_composition lookup 填入 |

---

## [0.26.0] — 2026-06-18

### 架构一致性优化 — 场景参数下沉 + SCENE_TYPES 动态化 + 元数据工具化

**背景**：CONSTITUTION 被反转——Role doc 持有场景特定参数表（dp.md L90-97 / writer.md L145-152 / sound-designer.md L78-85），而非 Scene doc 自包含。加场景需碰 8 文件，核心问题是必须项远超 2 个。

**方案**：场景参数下沉到 scene doc、SCENE_TYPES 从硬编码改为 SKILL.md 路由树动态解析、手动 YAML 元数据替换为工具驱动。

**变更概要**：

| 类别 | 变更 |
|------|------|
| **场景参数下沉** | 4 个 scene doc 新增「角色参数」节（灯光策略 + 情绪曲线 + 音效密度）；3 个 role doc 删除场景参数表，替换为 scene doc 引用 |
| **SCENE_TYPES 动态化** | `build_index.py` 从 SKILL.md 路由树解析场景类型（新增 `parse_scene_types_from_skill_md()`）；`_TEMPLATE.md` 场景值改为引用 SKILL.md |
| **元数据工具化** | 新建 `scripts/inventory.py`（动态文件清单，替代 registry.yaml）；`build_index.py --check --deps`（死链接检测，替代 dependencies.yaml）；删除 `metadata/registry.yaml` + `dependencies.yaml`；`fields.yaml` enum_values 标注自动生成 |
| **CONSTITUTION 修订** | 元数据治理章从手动 3-YAML → 工具驱动；Directory Layout 更新；版本号 bump |

**新增文件**：
- `scripts/inventory.py` — 动态文件清单（160 行，支持 --json / --deps / --list-roles）

**删除文件**：
- `metadata/registry.yaml` — 713 行手动文件注册表
- `metadata/dependencies.yaml` — 149 行手动依赖图

**修改文件**（共 12 个）：
- `references/scenes/{studio-ad,product-demo,logo-animation,sci-fi}.md` — +120 行场景参数
- `references/roles/{dp,writer,sound-designer}.md` — -24 行场景表，+9 行引用指令
- `scripts/build_index.py` — +117 行（动态 SCENE_TYPES + --deps + --list-scenes）
- `references/cases/_TEMPLATE.md` — 场景值引用 SKILL.md
- `metadata/fields.yaml` — enum_values 自动生成，affected_roles/phases 修正
- `CONSTITUTION.md` — 63 行修订
- `SKILL.md` — 版本号 v0.25.1 → v0.26.0

**影响**：
- 加场景从 8 处 → 2 处（scene doc + SKILL.md 路由树加一行）
- SCENE_TYPES 从 4 副本硬编码 → SKILL.md 路由树为唯一权威源
- 元数据从手动维护 → 工具自动扫描

**迁移指南**：
- 无需迁移。所有 38 案例 frontmatter 未变，INDEX.md 生成结果一致。
- 新增场景类型时：创建 `references/scenes/<type>.md` + 在 SKILL.md 路由树加一行 → `build_index.py --check` 自动识别。

## [0.25.0] — 2026-06-16

### 重大变更 — INDEX.md 自动化（build_index.py）

**背景**：INDEX.md 的 6 张交叉引用表（710+ 项手动映射）长期由 Agent 手动维护，每新增案例需修改 6-7 张表，经常出现遗漏、重复和技术名不一致。3 个 INDEX 修复 commit 证明了手动维护的不可持续性。

**方案**：所有案例文件增加 YAML frontmatter，INDEX.md 由 `scripts/build_index.py` 自动生成。

**新增文件**：
- `scripts/build_index.py` — 核心索引生成脚本（629 行）
  - 从案例 YAML frontmatter 读取元信息 + 技法标签 + 风格 + 场景关联
  - 自动生成全部 6 张交叉引用表
  - 内置校验器：检测命名不一致（编辑距离）、重复 ID、缺失必填字段
  - 三种模式：`--check`（CI）、`--write`（生成）、`--diff`（预览）
- `scripts/migrate_to_frontmatter.py` — 一次性迁移脚本（260 行）
  - 解析 38 个旧案例的「元信息」表和「技法标签」段
  - 自动生成 YAML frontmatter 并插入案例文件

**修改文件**：
- `references/cases/*.md` — 全部 38 个案例增加 YAML frontmatter
  - 技法自动从旧格式迁移（解析成功率 100%）
  - 清理 8 处 substring containment 命名不一致（如 "微观史诗"→"微观史诗叙事"）
- `references/cases/INDEX.md` — 从手动变成自动生成产物（869→996 行）
  - 新 INDEX.md 标注 "本文件由脚本自动生成，禁止手动编辑"
  - SOP 更新为 `python scripts/build_index.py --write`
- `SKILL.md` — v0.24.0→0.25.0，新增「INDEX.md 自动化」章节
- `metadata/registry.yaml` — Total files 72→75, Phase 3: 12→13

**案例 YAML frontmatter 格式**：
```yaml
---
id: BR2049
name: 银翼杀手2049
type: film
year: 2017
director: Denis Villeneuve
primary_scene: sci-fi
secondary_scene: studio-ad
tags: [巨物美学, 单一光源, 色彩叙事]
techniques:
  narrative: [沉默对白, 巨物美学叙事]
  cinematography: [单一光源, 环形构图]
  color: [色彩叙事, 雾霾黄+霓虹蓝]
  vfx: [粒子氛围, 全息投影]
  sound: [合成器低音+留白]
  creative: []
styles: [cyberpunk, epic, gritty, dreamy]
scene_relations:
  extra_strong: []
  extra_reference: [studio-ad]
---
```

**迁移指南**：
- 已有案例：已自动迁移完毕，无需手动操作。
- 新增案例：按 `_TEMPLATE.md` 创建后，运行 `python scripts/build_index.py --check && python scripts/build_index.py --write`。
- 修改案例技法：编辑 frontmatter → 运行 build_index.py → commit 案例文件 + INDEX.md。
- **禁止手动编辑 INDEX.md** — 所有数据来源于案例 frontmatter。

**校验能力**：
- ✅ 0 errors, 180 warnings（warnings 检测到 710+ 项技法中存在的命名漂移）
- 8 处高置信度 substring containment 重复已修复
- 剩余 180 条 warnings 大部分为跨角色技法共享通用词的误报（如 "无对白叙事" vs "无对白纯视觉叙事" 是不同技法）

### 影响范围
- 受影响文件：SKILL.md, INDEX.md, registry.yaml, CHANGELOG.md, 全部 38 个案例文件
- 新增文件：scripts/build_index.py, scripts/migrate_to_frontmatter.py
- 下游影响：无。INDEX.md 格式向后兼容，Agent 查询方式不变。
- 工作流变化：新增案例时不再手动更新 6 张 INDEX 表 → 只需填写 YAML frontmatter + 运行脚本。

### 后续修复 — v0.25.0 发布后（2026-06-17）

- **build_index.py**：`=` → `→`（INDEX.md header 文案统一连接符风格）
- **_TEMPLATE.md**（5 个 fix commit）：
  - YAML frontmatter 格式修正：注释移出 frontmatter、缩进/行内注释清理、Block Style 规范化
  - setext heading 渲染误判：行19 `---` → `***` + `extra_reference: []` 与 `---` 间加空行
  - `extra_strong`/`extra_reference` 恢复 `[]` 占位（与 `styles`/`creative` 一致）
- **build_index.py**：防御 `null` `scene_relations`（None → `[]`）

## [0.25.1] — 2026-06-17

### 场景类型硬校验

- **build_index.py**：`validate()` 新增场景类型校验 —— `primary_scene` 非空且必须在 `SCENE_TYPES` 中，`secondary_scene` 非空同理
- **WKW-ML.md**：`primary_scene` 从 `custom（艺术电影 / art-film）` → `custom`，"艺术电影"追加到 tags
- **PIXAR-LOGO.md**：`secondary_scene` 从 `animation` → `studio-ad`（animation 是否加入 SCENE_TYPES 待后续决策）
- **_TEMPLATE.md**：`primary_scene` / `secondary_scene` 说明行追加场景约束提示

---

## [0.24.0] — 2026-06-16

### 新增 — Phase 14-17: 4 案例（奢侈品×快消CGI×LOGO动画扩展）

**CHANEL-NO5-FILM — Chanel No.5 "The Film"**
- 类型：commercial — 案例库首个奢侈品案例
- 203行 / 14+ 技法 × 5 角色维度 × 2 创意策略
- 核心：明星叙事/逃离=产品隐喻, 音乐剧三幕, 反向灰姑娘, 金色时刻逆光, Debussy Clair de Lune, $33M媒介策略
- 填补：奢侈品品类 0→1

**COCA-COLA-HAPPINESS-FACTORY — Coca-Cola "Happiness Factory"**
- 类型：commercial — 案例库首个纯CGI快消案例
- 170行 / 13+ 技法 × 5 角色维度 × 2 创意策略
- 核心：微观史诗, 产品=神圣之物, 全CGI世界构建, 五世界专属色谱, 无对白纯视觉, 流体+玻璃渲染
- 填补：快消CGI品类扩展

**APPLE-EVENT-LOGO — Apple Event 开场LOGO合集**
- 类型：logo-animation — LOGO=事件品牌 案例
- 169行 / 12+ 技法 × 5 角色维度 × 1 创意策略
- 核心：LOGO=事件品牌, 单场次定制, 17种风格系统, 粒子/液态金属/手绘, 5秒=情感弧线
- 填补：LOGO动画第二极（与NIO-10TH-LOGO对比）

**PIXAR-LOGO — Pixar 开场LOGO (Luxo Jr.)**
- 类型：logo-animation — LOGO=角色IP 案例
- 145行 / 10+ 技法 × 5 角色维度 × 1 创意策略
- 核心：LOGO=角色IP, 物理喜剧, 30年品牌IP, 三层声音签名, 每部电影定制
- 填补：LOGO动画第三极（角色化）

### 类型覆盖
- commercial 23→25
- logo-animation 1→3
- 案例总数 32→38
- 新增品类：奢侈品(1), 快消CGI(1), LOGO动画扩展(2)
- LOGO动画三种哲学光谱完成：NIO(叙事载体) ↔ Apple(事件品牌) ↔ Pixar(角色IP)

---

## [0.23.0] — 2026-06-16

### 新增 — NIO-10TH-LOGO 案例（蔚来十周年 × 3D动态图形 × LOGO=叙事载体）

**案例新增：NIO-10TH-LOGO — 以10为灵感，蔚来十周年标识焕新**
- 类型：logo-animation（LOGO 动画）— 案例库首个纯 LOGO 动画案例
- 11+ 技法 × 5 角色维度 × 2 创意策略
- 核心技法：LOGO=叙事载体, 九大里程碑快切叙事, 3D材质连续变换, PBR真实物理渲染, O形传送门转场, LOGO居中固定构图, 里程碑专属色谱九段递进, 粒子光线网络, SFX材质同步
- 特征：1:21, 2024年, 蔚来官方B站(7.6万播放), 11个品牌价值观开场+9个里程碑中段+最终LOGO揭示, IO=10(隐藏创意), 全3D CGI无实拍
- 独特价值：首个纯LOGO动画案例, IO=10的LOGO考古学创意, 材质变换的叙事创新

### 类型覆盖
- logo-animation 标签 2→3 案例（新增纯 LOGO 动画）
- 案例总数 31→32

---

## [0.22.0] — 2026-06-16

### 新增 — ACHROMA 案例（Grim Yacht Film × AI全流程生成 × 色彩隐喻叙事 × 科幻短片）

**案例新增：ACHROMA — ACHROMA / 失色**
- 类型：short-film（AI 科幻短片）— 案例库首个 AI 全流程+完整叙事的短片案例
- 11+ 技法 × 5 角色维度
- 核心技法：色彩隐喻叙事, 六段压缩叙事弧线, AI不连贯美学, AI生成虚拟运镜, 对称建筑构图, 低角度巨物压迫运镜, 彩色→灰阶渐变叙事, 扩散模型全流程生成, 风格迁移色彩抽离, Dune风格宏伟配乐, 静默=绝望设计
- 特征：2:03, 2024年, Grim Yacht Film, 扩散模型+风格迁移全流程生成, 女声空灵咏叹, 六段叙事弧线(序幕→入侵→荒芜→发现→抵抗→回归), 零对白纯视觉叙事
- 独特价值：首个 AI 全流程+完整叙事的科幻短片, 与 MACHINE-HALLUCINATION 形成「叙事AI vs 纯实验AI」对照, 色彩=希望隐喻的教科书级应用

### 类型覆盖
- short-film 1→2（AI 科幻短片扩展）
- 案例总数 30→31

---

## [0.21.0] — 2026-06-16

### 新增 — MACHINE-HALLUCINATION 案例（Refik Anadol × AI数据雕塑 × 潜空间漫游 × 实验影像）

**案例新增：MACHINE-HALLUCINATION — Machine Hallucination / 机器幻觉**
- 类型：experimental（实验影像）— 案例库首个实验影像类型！
- 15+ 技法 × 5 角色维度
- 核心技法：数据叙事, 非叙事纯视觉流, 机器幻觉作为叙事结构, 三章递进结构, 去人类中心叙事, 虚拟空间漫游运镜, 数据密度透视, 潜空间连续飞行, 第一人称沉浸视角, 数据驱动色谱递进, GAN潜空间连续生成, 粒子数据场, AI数据雕塑渲染, 多面投影映射, 环境电子三章递进配乐, 声音驱动视觉同步, 空间音频生成式配乐
- 特征：5:36, 2019年ARTECHOUSE New York首展, Refik Anadol Studio, 声音设计Kerim Karaoglu, 4面墙+地板360°投影, GAN在100M+纽约城市图像上训练
- 独特价值：打破29案例全部叙事驱动/商业广告/纪录片格局, 首个AI数据雕塑案例, 首个无对白无产品纯视觉案例, 首个360°沉浸式投影案例, 与KOYAANISQATSI形成「机器幻觉 vs 人类观察」对照

### 类型覆盖
- experimental 0→1（填补案例库最大类型缺口）
- 案例总数 29→30

---

## [0.20.0] — 2026-06-16

### 新增 — APPLE-EDUCATION 案例（Apple教育品牌片 × 教室叙事 × CGI隐喻 × 品牌使命）

**案例新增：APPLE-EDUCATION — Apple Education: Ready for every learning opportunity**
- 类型：commercial（品牌使命型广告）
- 20+ 技法 × 5 角色维度 × 4 创意策略维度
- 核心技法：教室微故事叙事, CGI隐喻叙事(Amazona鹦鹉群), 品牌使命叙事, 产品退位叙事, 师生共创叙事, 自然光课堂摄影, 学生视线高度运镜, CGI鹦鹉群集成, 原创indie-pop配乐
- 特征：1:47, 4553万播放, Ms. Charlene教师, 15-20名学生, CGI鹦鹉隐喻创造力, 零产品规格
- 独特价值：首个品牌使命型案例（不同于3C产品介绍片和快闪广告）、首个CGI动物隐喻案例、首个教育场景案例、首个「产品退位=品牌上位」策略案例

### 新增 — APPLE-EVENT-HIGHLIGHTS 案例（Apple九月发布会集锦 × 产品速览 × 密度叙事）

**案例新增：APPLE-EVENT-HIGHLIGHTS — Catch up quick | Apple September event highlights**
- 类型：commercial（发布会集锦型广告）
- 20+ 技法 × 5 角色维度 × 4 创意策略维度
- 核心技法：产品速览叙事, 密度递增结构, 产品对比排列, 女声非正式旁白, 无故事纯信息叙事, CGI内部透视, 多产品并列构图, 功能可视化动画, 女声快节奏旁白, 信息压缩策略
- 特征：2:35, 255万播放, 7款产品(2分35秒), Tim Cook开场, 女声快节奏旁白(~190wpm), 46:1压缩比
- 独特价值：首个发布会集锦案例、首个多产品速览格式案例、首个「无故事纯信息」叙事案例、与APPLE-EDUCATION形成「使命vs信息」「慢vs快」「情感vs功能」极端对照

### 类型覆盖
- commercial 20→23（新增教育品牌片×1 + 发布会集锦×1）
- 案例总数：27→29

## [0.19.0] — 2026-06-16

### 新增 — APPLE-FLASH 案例（Apple快闪产品美学 × AirPods Pro 3 + MacBook Neo all-new 双片对比）

**案例新增：APPLE-FLASH — Apple快闪产品美学（双视频对比分析）**
- 类型：commercial（超短片产品广告，合计1分23秒）
- 20+ 技法 × 5 角色维度 × 5 创意策略维度
- 核心技法：特征罗列叙事, 音乐驱动叙事, 无旁白纯视听叙事, 顶拍手部编舞, 身体即产品载体, 霓虹电子色谱, glitch数码故障转场, 抽象几何动画合成, 电子鼓打贝斯驱动, indie-pop配乐, 拟音同步打击
- 特征：AirPods Pro 3 (48s, 281万播放) + MacBook Neo all-new (35s, 488万播放)，均无传统旁白，音乐驱动剪辑，文字叠加传递产品信息
- 来源：YouTube 官方视频通过 video_analyze 两轮分析（H.264 编码，成功绕过 av1 陷阱）
- 独特价值：首个合并双视频对比分析案例，提取 Apple 超短片「快闪公式」（音乐驱动+无旁白+文字覆盖+身体交互），展示同一套公式在可穿戴产品 vs 笔记本电脑上的差异化应用
- 类型覆盖新增：commercial×21（总计 27 案例，类型枚举未变）

### 关键教训

- **video_analyze 可用于 H.264 编码视频**（此前认为 DeepSeek 不支持 video_analyze，实际是 av1 编码导致 400/413 错误）
- **Android client 可绕过 YouTube bot 检测**（`--extractor-args "youtube:player_client=android"`）
- **超短片（<1分钟）合并处理效率高**：两支配对短片拆解为一个案例，技法提取聚焦「共性公式」而非逐片重复

## [0.18.0] — 2026-06-15

### 新增 — IPAD-AIR-M4 案例（iPad Air M4 × 场景融入叙事 × 紫色视觉锚点 × M4）

**案例新增：IPAD-AIR-M4 — Introducing iPad Air with M4**
- 类型：commercial（3C产品介绍片）
- 20 技法 × 5 角色维度 × 4 创意策略维度
- 核心技法：场景融入叙事, 碎片化生活蒙太奇, 产品即场景配件, 低角度日常仰视, 屏幕自发光照明, 遮挡式场景转场, 独立民谣配乐, 环境音自然融入
- 特征：1:10, 紫色iPad Air, M4芯片, Magic Keyboard, 6+场景切换, 生活即创作叙事
- 来源：YouTube 官方视频通过 vision_analyze 多帧分析（DeepSeek 不支持 video_analyze, 使用 1fps 帧提取+vision 分析替代）
- 独特价值：首个「场景融入」叙事案例（产品藏入场景而非抽离展示）、首个遮挡式转场案例、首个紫色视觉签名策略案例、与 IPHONE-AIR 形成「神圣悬浮vs生活融入」对照体系

### 新增 — IPHONE-AIR 案例（iPhone Air × 极致轻薄叙事 × 悬浮美学 × A19 Pro）

**案例新增：IPHONE-AIR — Introducing iPhone Air**
- 类型：commercial（3C产品介绍片）
- 21 技法 × 5 角色维度 × 4 创意策略维度
- 核心技法：极致轻薄叙事, 悬浮失重隐喻, 工业解剖叙事, 芯片聚光揭示, 侧剖面零度视角, 爆炸分解CGI, 芯片聚光灯渲染, 无旁白纯视觉叙事
- 特征：2:30, 800万播放, A19 Pro芯片, 无旁白, Clark "Lambent Rag" 配乐
- 来源：YouTube 官方视频通过 vision_analyze 多帧分析
- 独特价值：首个「薄即信仰」单一属性极致放大案例、首个无旁白纯视觉叙事案例、首个芯片聚光揭示（心脏揭示仪式）案例、与 IPHONE17PRO 形成「设计vs制造」对照体系

---

## [0.16.0] — 2026-06-15

### 新增 — MACBOOK-NEO 案例（MacBook Neo 产品介绍 × 解构重组叙事 × 手部交互 × $599）

**案例新增：MACBOOK-NEO — Hello, MacBook Neo**
- 类型：commercial（3C产品介绍片）
- 25+ 技法 × 5 角色维度 × 4 创意策略维度
- 核心技法：解构重组叙事, 价格锚点叙事, 手部交互运镜, 定格装配镜头, 零件飞入装配CGI, 图标实体化动画, 虚实手部交互合成, 四色年轻化色谱, 温暖男声旁白
- 特征：3:50, 4款配色（Citrus/Blush/Indigo/Silver）, A18 Pro芯片, 16小时续航, $599起售价, 手部占比约40%画面
- 来源：YouTube 官方视频通过 video_analyze 两轮深度分析
- 独特价值：首个入门级产品案例、首个价格锚点策略案例、首个手部交互驱动案例、首个四色年轻化策略案例

**元数据更新**
- metadata/registry.yaml：+9 行, Total files: 65→66, Phase 8: 8→9
- references/cases/INDEX.md：+1 主注册表行, +4 叙事技法, +5 镜头技法, +3 色彩技法, +5 特效技法, +4 声音技法, +4 创意广告技法, 5 风格扩充, 6 角色维度扩充
- SKILL.md：version 0.15.0→0.16.0

**统计**：案例 25→26 (film×4, commercial×18, short-film×1, music-video×1, animation×1, documentary×1)
