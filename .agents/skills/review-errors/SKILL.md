---
name: review-errors
description: >-
  Use this skill whenever the user invokes /review-errors or asks to review their writing
  weaknesses, error cards, and pending expressions. Runs a 3-minute high-density synthesis
  drill combining 02-areas/writing-errors/ radar cards and the pending expression pool,
  updates mastery (0/2 -> 1/2 -> 2/2), logs results to daily notes, and prompts wiki promotion.
---

# Review Errors (`/review-errors`)

1. Read `AGENTS.md` and `05-skills/review-errors.md`.
2. **Stage 1 (Radar Scan & Target Lock)**:
   - Read `02-areas/writing-errors/00-错题雷达索引.md`, relevant `02-areas/writing-errors/err-*.md` cards, and `01-projects/CET6-10天500分/六级写作表达复现池.md`.
   - Select top `高危` error card(s) + 2–4 pending expressions (`0/2` or `1/2`).
3. **Stage 2 (3-Min Synthesis Drill)**:
   - Display a brief 1-line target reminder (error type + 1-second exam defense) and immediately issue **2 high-density questions**:
     - **Q1 (原句挖空改错)**: 1 real historical sentence from `err-*.md` with 2–3 blanks targeting grammar + collocation traps.
     - **Q2 (跨话题打包中译英)**: 1 Chinese sentence in a CET-6 topic context packing 2–3 pending expressions + 1 reusable sentence skeleton.
4. **Stage 3 (Immediate Contrast Feedback — No Grinding)**:
   - Grade Q1 & Q2 directly upon user response.
   - If an item is missed or awkward: immediately explain *why* with an Error vs. Idiomatic contrast and keep it at `0/2` (do not force repeated retries).
   - If an item passes: advance `0/2 -> 1/2` or `1/2 -> 2/2` (move `2/2` items to `Mastered` and decrement `pending_count`).
5. **Stage 4 (Auto-Sync & Promotion Prompt)**:
   - Update `01-projects/CET6-10天500分/六级写作表达复现池.md` (`last_review_round`, `pending_count`, statuses).
   - Update `02-areas/writing-errors/00-错题雷达索引.md` and relevant `err-*.md` cards (including any newly exposed blind spots).
   - Append the `/review-errors` summary (score, passed/missed contrasts, next direction) to `00-inbox/daily/YYYY-MM-DD.md`.
   - If an error pattern reaches `2/2` mastery or repeats `>= 3` times, prompt the user to draft a `06-wiki/` promotion (always via `00-inbox/_staging/` two-stage confirmation).
   - Always end with an explicit Memory Receipt containing **5 Contextual Recall Hooks** (vivid micro-scenarios in Chinese—never dry dictionary prompts—sampled from `02-areas/vocab-chunks/考场易卡词汇缺口库.md`, **explicitly displaying each entry's vocab gap ID such as `` `V25` `` / `` `S6` `` — NEVER omit the ID**, pairing **action/prepositional forms** vs. **noun forms** without spoiling English answers, and encouraging the user to speak aloud).
