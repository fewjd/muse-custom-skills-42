# Confirm UI — Recommendation and Result Schemas

Detail for [`confirm_ui.md`](vendor/ppt-master/scripts/docs/confirm_ui.md):
the full Stage-1 and Stage-2 recommendation examples and the final
`result.json` shape. UI recommendations, selection and result files live under
`<project_path>/confirm_ui/`.

## Input — `recommendations.stage1.json` (includes template options)

Author the Stage-1 communication recommendation with embedded
`template_options`. Template facts may inform canvas/page recommendations but
never rewrite the confirmed communication goal. The template block supplies
candidate display state and does not confirm a choice.

```json
{
  "stage": "stage1",
  "lang": "zh",
  "primary_language": "zh-CN",
  "template_options": {
    "schema_version": 1,
    "phase": "template",
    "lang": "zh",
    "default_mode": "free_design",
    "explicit_workspace_roots": []
  },
  "recommend": {
    "canvas": "ppt169"
  },
  "audience": { "value": "公司管理层，包括财务与产品负责人" },
  "communication_intent": {
    "value": "先汇报进展并暴露交付风险，再推动管理层决定下一阶段投入"
  },
  "audience_outcome": {
    "value": "管理层能比较三个选项、接受风险判断，并选定一条获得预算的路径"
  },
  "core_message": {
    "value": "现在为方案 B 增加投入，能以可接受的成本守住发布时间"
  },
  "delivery_context": {
    "value": "主要为有主讲的 20 分钟管理层现场评审；次要为会后独立阅读的审批材料"
  },
  "artifact_afterlife": {
    "value": "作为审批记录、项目交接依据和季度审计材料"
  },
  "content_divergence": { "value": "" }
}
```

All seven Stage-1 prose values may be blank. `primary_language` is required
canonical BCP-47. The server normalizes legacy English / Chinese / Japanese /
Korean aliases, rejects `und` and Chinese without script/region, and carries it
forward; `lang` is UI-only. Prose submits verbatim, including `""`. A profile's
`{ "locked": true }` value is read-only, persisted, and stripped of that marker
in final `result.json`.

After Stage 1 is confirmed, create `recommendations.stage2.json` with the
complete solution; leave Stage 1 unchanged (the server folds confirmed
communication fields back in when serving the page).

## Input — `recommendations.stage2.json`

**Stage-2 production contract**: the server rejects the recommendation file
unless `recommend.generation_mode`, boolean `refine_spec.value`, and
`design_spec_depth.value` as `brief` or `complete` are present;
`recommend.image_ai_path` is additionally required when `image_usage` includes
`ai`. Final submission must retain the corresponding direct values
(`generation_mode`, boolean `refine_spec`, `design_spec_depth`, and conditional
`image_ai_path`) or confirmation is rejected. `design_spec_depth: brief` is
rejected when `generation_mode` is `split` or `refine_spec` is `true`; those
conditions require `complete`. A legacy `result.json` without the field is read
as `complete`, while a Stage-2 recommendation without it is invalid. Formula
realization is Executor-owned and is not a Stage-2 choice. Legacy
recommendation/result objects may contain `formula_policy`; the server
tolerates the extra field but does not render or persist it in a new receipt.

```json
{
  "stage": "stage2",
  "selection_sha256": "<copy from the current template_selection.json>",
  "lang": "zh",
  "recommend": {
    "delivery_purpose": "balanced",
    "mode": "custom",
    "visual_style": "custom",
    "image_strategy": "custom",
    "image_usage": ["ai", "provided"],
    "image_ai_path": "auto",
    "generation_mode": "continuous"
  },
  "page_count": { "value": "12-15" },
  "image_notes": { "value": "封面和章节页用 AI 主视觉；产品页优先用户素材。" },
  "proactive_speaker_notes": { "value": true },
  "proactive_custom_animations": { "value": false },
  "proactive_narration_audio": { "value": false },
  "refine_spec": { "value": false },
  "design_spec_depth": { "value": "brief" },
  "design_directions": {
    "selected": 1,
    "candidates": [
      {
        "id": "executive-clarity",
        "name": "稳妥专业",
        "note": "以瑞士极简为主，融合柔和圆角与编辑出版风格。",
        "mode": "custom",
        "mode_behavior": "以 pyramid 作为唯一目录基底，为当前风险决策材料定制两次结论闸门；标题保持判断句，每章先给判断，再用证据展开并以可执行结论收束。",
        "visual_style": "custom",
        "visual_style_behavior": "由 swiss-minimal 负责精确栅格和大留白，soft-rounded 负责少量关键容器的轮廓与轻微抬升，editorial 负责细规则、边注与证据层级；标题锐利，正文中性，装饰只标记推理关系。",
        "icons": "tabler-outline",
        "color": { "name": "冷静专业", "palette": {
          "background": "#FFFFFF", "secondary_bg": "#F4F6F8",
          "primary": "#1A3A6B", "accent": "#E8A317",
          "secondary_accent": "#4A7BB5", "body_text": "#1D2430"
        } },
        "typography": {
          "name": "微软雅黑 + Arial",
          "heading": { "primary": "Microsoft YaHei", "english": "Arial", "css": "sans-serif" },
          "body": { "primary": "Microsoft YaHei", "english": "Arial", "css": "sans-serif" },
          "body_size": 24
        },
        "image_strategy": {
          "name": "编辑式证据图",
          "rendering": "custom",
          "visual": "简化矢量主体配合编辑式注释与局部材质对比",
          "mood": "审慎、可信，像调查报道中的证据插图",
          "behavior": "由 vector-illustration 负责清晰轮廓，minimalist-swiss 负责留白构图，screen-print 负责克制的半调纹理，warm-scene 负责暖光与可信氛围；四者服从同一平面主体和当前演示文稿颜色角色，避免写实景深与装饰性渐变。"
        }
      }
    ]
  }
}
```

The example shows one candidate's complete shape; the actual array repeats
that shape for exactly three candidates. Every candidate requires a unique
stable `id`, literal `custom` mode/style/rendering with localized behavior, an
icon value, complete six-role palette, complete heading/body stack, and
complete image strategy even when `recommend.image_usage` excludes AI.

## Output — `result.json` (written on submit, read by the AI)

```json
{
  "primary_language": "zh-CN",
  "canvas": "ppt169",
  "page_count": "12-15",
  "audience": "...",
  "communication_intent": "Report progress and expose risk first; then obtain an investment decision",
  "audience_outcome": "The committee compares the options and chooses one funded path",
  "core_message": "Fund option B now to protect the launch date at acceptable incremental cost",
  "delivery_context": "Primary: presenter-led 20-minute leadership review; secondary: reader-led approval copy shared afterward",
  "artifact_afterlife": "Approval record, hand-off reference, and audit trail",
  "content_divergence": "freely restructure and expand within the source",
  "mode": "custom",
  "mode_behavior": "...",
  "visual_style": "custom",
  "visual_style_behavior": "...",
  "color": { "name": "...", "palette": { "background": "#...", "secondary_bg": "#...", "primary": "#...", "accent": "#...", "secondary_accent": "#...", "body_text": "#..." } },
  "icons": "tabler-outline",
  "typography": { "name": "...", "heading": { "primary": "...", "english": "...", "css": "..." }, "body": { "primary": "...", "english": "...", "css": "..." }, "body_size": 24, "body_size_unit": "px", "sizes": { "title": 42, "subtitle": 32, "annotation": 18 } },
  "delivery_purpose": "balanced",
  "image_usage": ["ai", "provided"],
  "image_notes": "封面和章节页用 AI 主视觉；产品页优先用户素材，缺口页可用占位符。",
  "image_ai_path": "auto",
  "image_strategy": { "name": "方案 A", "rendering": "custom", "visual": "...", "mood": "...", "behavior": "..." },
  "proactive_speaker_notes": true,
  "proactive_custom_animations": false,
  "proactive_narration_audio": false,
  "generation_mode": "continuous",
  "refine_spec": false,
  "design_spec_depth": "brief",
  "stage": "final",
  "status": "confirmed",
  "confirmed_at": "2026-06-15T11:44:44"
}
```

The shape above is final for Strategist confirmation. It intentionally
contains no template-selection field: `template_selection.json`, its agent
handoff, and the installed project-local state own the parallel Stage-1
decision. The proactive-execution values are independent flat booleans in
`result.json`; old recommendations and results that omit them resolve to
`true / false / false`. They remain raw evidence even when
`proactive_speaker_notes` is `false` and `proactive_narration_audio` is
`true`; Strategist owns the effective dependency resolution. Selected custom
values use `mode: custom` + `mode_behavior`, `visual_style: custom` +
`visual_style_behavior`, or `image_strategy.rendering: custom` + `behavior`.
During Design Spec and lock authoring, Strategist projects optional
`mode_references`, `visual_style_references`, or `image_rendering_references`
only when that confirmed behavior actually uses named catalog sources. These
lists have no fixed item limit. One item may carry the complete preset behavior
unchanged; with several, each owns a distinct executable contribution.
Genuinely novel custom behavior has no reference list. The Stage-1 intermediate
write retains the communication contract for Stage 2. Legacy final results
without `design_spec_depth` resolve to `complete` when read by the server.

Canvas/icons retain free-text edge cases; color/typography retain
`name: "custom"`; image usage remains a source-id array plus `image_notes`.
