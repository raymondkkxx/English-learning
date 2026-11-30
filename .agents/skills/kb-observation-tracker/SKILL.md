---
name: kb-observation-tracker
description: >-
  Use this skill when the user asks to start an observation task (/observe), logs a new
  sample for an ongoing observation, or asks to synthesize collected observation samples
  into a tacit principle or analysis.
---

# Observation Tracker (`kb-observation-tracker`)

1. Read `AGENTS.md`, `05-skills/observation-tracker.md`, and `_context/active-observations.md`.
2. To create a new task: align on target, signals, and low-friction recording method; draft using `03-resources/templates/tpl-observation-task.md` in `02-areas/observations/` (or `01-projects/`), confirm with user, and update `_context/active-observations.md`.
3. When new samples arrive: store raw `field-note` in `00-inbox/daily/` or `06-wiki/sources/`, append wikilink to the task card, and update `current_samples` and `_context/active-observations.md`.
4. When `current_samples >= min_samples`: synthesize patterns + counterexamples with full evidence backlinks and propose promotion to `06-wiki/` for user confirmation.
5. Always end your reply with an explicit Memory Receipt.
