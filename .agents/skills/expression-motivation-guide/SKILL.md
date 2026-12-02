---
name: expression-motivation-guide
description: >-
  Use this skill whenever the user feels they have "nothing to say", lacks inspiration or
  expression motivation, or gets stuck before Chinese/English speaking and essay writing.
  Expands the user's thinking by firing a wide, multi-angle Question Storm (without forcing
  the agent's own framing), lets the user pick what resonates, and helps turn it into an
  outward-facing claim (plus optional English micro-output scaffolding).
---

# Expression Motivation Guide (`expression-motivation-guide`)

1. Read `AGENTS.md`, `05-skills/expression-motivation-guide.md`, and `_context/daily-todo.md`.
2. **Stage 1 — Multi-Angle Question Storm (Expand, Never Funnel)**:
   - Do **NOT** force a single line of questioning or inject the agent's own preconceived stance.
   - Instead, fire **10–15 diverse, open-ended questions** grouped across distinct angles (based on Huang Zhizhong's 5 self-interview dimensions + concrete life/cost/contrast angles):
     - **Impact & Origin** (who/what shaped you)
     - **Emotion & Friction** (what annoys, bores, or surprises you)
     - **Pushback & Misconception** (what common view do you disagree with or want to nuance)
     - **Price & Lesson** (what cost you time, money, or a pitfall)
     - **Standing & Concrete Scene** (where have you actually seen or experienced this)
     - **Reverse / Extreme** (what if the opposite were true, or what's the hidden upside/downside)
   - Explicitly tell the user: *Pick any 1–2 questions that spark a reaction—or go off-script—and ignore the rest.*
3. **Stage 2 — Catch & Outward Push ("向外推" Formula)**:
   - Follow the user's chosen thread without hijacking it.
   - Only after the user shares their raw thought/story, help them apply the "向外推" formula if needed: *"Because of this experience/view, what claim, reminder, or method do you want to give the reader/listener?"*
4. **Stage 3 — Expression Material Card (+ English Bridge if applicable)**:
   - Summarize into a compact card: **User's Anchor** + **Outward Claim (1 sentence)** + **2–3 Supporting Angles**.
   - In English writing/speaking mode, add **1–2 English core sentences + 2–3 reusable chunks**.
   - Append the raw material & card to `00-inbox/daily/YYYY-MM-DD.md` and end with a Memory Receipt.
