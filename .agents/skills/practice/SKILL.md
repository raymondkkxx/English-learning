---
name: practice
description: >-
  Use this skill whenever the user invokes /practice, expresses frustration/stalling during writing
  ("不行了", "改不动了", "给答案"), or right after generating a standard model essay/paragraph.
  Diagnoses exposed writing problems, predicts future high-frequency vocabulary gaps, and prescribes
  a concrete 4-step active internalization drill from the model text.
---

# Practice & Internalization (`/practice`)

1. Read `AGENTS.md` and `05-skills/practice.md` (and check `02-areas/writing-errors/00-错题雷达索引.md` + current draft/model text in context).
2. Trigger automatically when:
   - The user explicitly runs `/practice`; OR
   - During `writing-paragraph-linter`, the user says "不行了 / 改不动了 / 给答案" (or similar surrender/rescue phrases); OR
   - The agent has just generated a standard model paragraph/essay or rescue final draft.
3. Deliver 4 concrete, grounded sections (based strictly on observed errors and the current topic—never generic filler):
   - **Section 1: Exposed Problem Diagnosis** — Summarize the 3–4 real root weaknesses revealed in this writing attempt (grammar traps, Chinglish collocation, vocabulary gaps, spelling slips).
   - **Section 2: Future Vocabulary Gap Forecast (Dual-Form + Short Examples)** — Predict 3 categories of high-frequency words/chunks the user is likely to blank on when writing P2/P3 or similar CET-6 topics. Every predicted item **must be paired in two grammatical forms, each with a concise 6–12 word example sentence**: **(1) Action/Prepositional/Modifier form** (for predicates/adverbials) AND **(2) Noun/Nominalized form** (for subjects/objects), keeping spelling safe.
   - **Section 3: 4-Step Model Internalization Plan (10 Min)** — Actionable steps to turn the model text into active output (chunk extraction -> blind back-translation -> cross-topic skeleton transfer -> 20-second final checklist).
   - **Section 4: Immediate 1-Minute Micro-Drill** — Give 2 quick Chinese cues derived from the model text so the user can start practicing immediately if they want.
4. Sync predicted vocabulary gaps into `02-areas/vocab-chunks/考场易卡词汇缺口库.md`, append the `/practice` diagnosis and plan to `00-inbox/daily/YYYY-MM-DD.md`, and end with an explicit Memory Receipt that includes **5 Contextual Recall Hooks** (vivid micro-scenarios in Chinese—never dry dictionary prompts—sampled from `考场易卡词汇缺口库.md`, **explicitly displaying each entry's vocab gap ID such as `` `V25` `` / `` `S6` `` — NEVER omit the ID**, pairing action/noun forms without spoiling English answers, and encouraging the user to speak aloud).
