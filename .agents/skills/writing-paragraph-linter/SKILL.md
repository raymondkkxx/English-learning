---
name: writing-paragraph-linter
description: >-
  Use this skill when the user wants to practice essay paragraph writing (especially Cultural Heritage
  or other topics in 02-areas/vocab-chunks/) using existing chunks and sentence patterns with a
  strict Grammar Linter feedback loop, self-correction, and 3-minute instant trap drills.
---

# Writing Paragraph Linter (`writing-paragraph-linter`)

1. Read `AGENTS.md`, `05-skills/writing-paragraph-linter.md`, and `_context/daily-todo.md`.
2. Load topic materials on demand from `02-areas/vocab-chunks/01-文化传承-200语块-完整句对照版.md`, `02-areas/vocab-chunks/五大话题-万能观点底牌速查卡.md`, and `02-areas/reading-writing/六级考研阅读翻译100句型/00-六级考研阅读翻译100句型-MOC.md`, plus recent writing error patterns in `00-inbox/daily/`.
3. Follow the 4-stage loop strictly:
   - **Stage 1 (Mock Exam Prompt + Paragraph Scaffolding)**: Check `00-inbox/daily/` for an in-progress mock essay (`P1/P2/P3`) or generate 1 full CET-6 / Kaoyan-II style mock prompt with a 3-paragraph outline; assign 1 paragraph with sentence-by-sentence functional scaffolding (`S1/S2/S3`), 1 Chinese trump card, 3–4 target chunks, and 1 sentence pattern formula.
   - **Stage 2 (Strict Linter Loop)**: On round 1, report only `[Sentence #] [Error Type]` without giving answers or rewriting; if any error remains unresolved after 1 user revision (round 2), immediately provide the exact word-level fix (`wrong` -> `correct` + brief reason) instead of stalling, until `基础语法零错误（PASS）` or full-answer reveal.
   - **Auto-Trigger `/practice` Hook**: Whenever the user says surrender/rescue phrases ("不行了", "改不动了", "实在不会", "给答案") OR right after outputting a standard model paragraph/rescue final draft, **immediately invoke the `practice` workflow** (`05-skills/practice.md`) to diagnose exposed issues, forecast future vocabulary gaps, and give a concrete 4-step model internalization plan.
   - **Stage 3 (3-Min Trap Drill)**: Immediately after PASS, issue 1 sentence-correction + 1 Chinese-to-English trap sentence targeting the round's top error (or historical pitfall if first-try PASS), embedding the round's chunks.
   - **Stage 4 (Lightweight Memory Sync)**: Append the final PASS paragraph, error types, and drill result to `00-inbox/daily/YYYY-MM-DD.md`; prompt for rule promotion if any error reaches ≥ 3 occurrences.
4. Always end every writing/Linter reply with an explicit Memory Receipt that includes **5 Contextual Recall Hooks** sampled from `02-areas/vocab-chunks/考场易卡词汇缺口库.md` (mixing current-round gaps and past high-miss items, **explicitly displaying each entry's vocab gap ID such as `` `V25` `` / `` `S6` `` — NEVER omit the ID**, pairing **action/prepositional forms** vs. **noun forms** without spoiling English answers). Never ask dry dictionary-style questions: frame each hook as a **vivid micro-scenario** (e.g., calling out a roommate, debating in class, self-talk) that sparks the urge to speak aloud and explicitly encourages the user to say it out loud. Also provide bracket-placeholder replacements in paired action/prepositional vs. noun forms, each accompanied by a short 6–12 word example sentence.
