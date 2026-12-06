---
name: writing-test-cet6
description: >-
  Use this skill whenever the user invokes /writing-test-cet6 or asks to predict
  this year's CET-6 essay directions and generate 5-8 tailored practice prompts
  combining high-frequency exam topics with their personal writing weaknesses.
---

# CET-6 Writing Prediction & Targeted Prompt Generator (`/writing-test-cet6`)

When triggered by `/writing-test-cet6` (or when the user asks for CET-6 essay predictions + targeted practice prompts), **skip small talk** and execute the following 4 steps.

## Step 1: Load User Weakness & Context Radar
Read the latest files to ensure predictions and prompts target **current** blind spots and avoid repeating recently practiced topics:
1. `02-areas/writing-errors/00-错题雷达索引.md` (identify top `高危` / `中危` error patterns and their 1-second defenses).
2. `01-projects/CET6-10天500分/六级写作表达复现池.md` (scan `0/2` and `1/2` pending expressions/grammar items `E*` / `G*`).
3. `02-areas/vocab-chunks/考场易卡词汇缺口库.md` & `02-areas/vocab-chunks/五大话题-万能观点底牌速查卡.md` (reusable chunks & trump cards).
4. Recent daily logs (`00-inbox/daily/YYYY-MM-DD.md`) and recent prediction lists in `01-projects/CET6-10天500分/` (to avoid duplicating prompts already practiced).

## Step 2: Predict This Year's CET-6 Writing Directions
Synthesize **4–5 high-probability CET-6 essay directions** for the current exam cycle, anchored in:
- **CET-6 Core Proposition**: 大学生综合素养（个人发展：能力品质 / 身心健康；社交人际：他人 / 团队 / 社会）× 三大时代背景（教育 / 数字化与 AI / 社会大环境）。
- **Exam Format Trends**: Mix of **给定首句型** (most frequent), **名言哲理评述型**, **重要性阐释型**, and **行动建议型**.
- Briefly note *why* each direction fits this year's exam trend and which existing trump cards (`五大话题-万能观点底牌速查卡.md`) can be reused.

## Step 3: Generate 5–8 Targeted Practice Prompts (Zero Duplication)
Output **5 to 8** high-simulation CET-6 prompts (`150–200 words`, `30 minutes`) that **combine high-frequency exam topics with the user's specific weaknesses**.
For **each** prompt, include:
1. **题号与标题** + **题型标签**（给定首句型 / 名言评述型 / 重要性阐释型 / 行动建议型）
2. **Directions**（标准英文六级题干，拼写与格式完全仿真）
3. **审题坐标**：`主题 × 时代背景` + 一句话“假想敌”破题提示
4. **精准狙击弱点（必含）**：
   - 触发的错题雷达防线（如 `#err/clause` `is that + 真主语 + 真谓语`、`#err/collocation` 冠词/动宾搭配、`#err/nonfinite` `rather than` 两端 `-ing` 对齐）
   - 可顺手清仓的 `六级写作表达复现池` 编号（如 `E2`, `E8`, `G4`, `G6` 等 `0/2` 表达）

> **Design Rule**: Every prompt must naturally invite at least 2–3 pending `0/2` expressions or high-risk grammar structures so practicing the essay doubles as an active error-clearing drill.

## Step 4: Handoff & Memory Receipt
1. Prompt the user to reply with a **题号（1–N）** to immediately start practicing:
   - Offer two modes: **先用 `/analyse` 拆题立意**，或 **直接写一段并用 `/writing-paragraph-linter` 逐句批改**。
2. Optionally save the generated prompt list to `01-projects/CET6-10天500分/YYYY-MM-DD-六级作文预测冲刺题单.md` (if a new batch is created) or note where it lives.
3. End with a clear **Memory Receipt（记忆回执）** per `AGENTS.md`:
   - 短期记忆（Inbox / Project）写入或未写入情况
   - 长期记忆（`06-wiki/` / `02-areas/`）本次召回的错题卡与底牌文件
   - 附带 **5 个情境提问钩子**（来自 `02-areas/vocab-chunks/考场易卡词汇缺口库.md`，**必须明示对应的易卡词汇 ID 如 `` `V25` `` / `` `S6` ``，严禁省略 ID**，仅中文生活/考场微语境提问，不剧透英文答案，鼓励开口说出来）。
