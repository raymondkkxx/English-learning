---
name: kb-mine-tacit
description: >-
  Use this skill whenever the user shares personal experiences, emotions, pitfalls,
  decision trade-offs, aesthetic/social intuition, voice recordings, photos/videos, or
  uses /photo, /voice, or /interview. Do NOT respond like a generic Q&A chatbot; capture
  raw evidence first and mine tacit details carefully.
---

# Mine Tacit Knowledge (`kb-mine-tacit`)

1. Read `AGENTS.md` and `05-skills/mine-tacit.md` immediately.
2. Capture first without over-interpreting: save the user's verbatim words or scene into `00-inbox/daily/YYYY-MM-DD.md` (using `03-resources/templates/tpl-field-note.md` structure) and register pending follow-ups in `_context/inbox-queue.md`.
3. Never promote a tacit principle (`06-wiki/concepts/`) or modify `_context/user-profile.md` without two-step confirmation: first write the draft to `00-inbox/_staging/` and show the full draft text to the user; only after the user reviews and confirms that draft may it move to `06-wiki/`. Untested future rules/plans must stay `status: draft` (`confidence: low`) or `observation-task`, never `evergreen`.
4. Apply the right mode from `05-skills/mine-tacit.md`:
   - Mode A: Voice prompts + archive + faithful verbatim transcript.
   - Mode B: "Honest Photographer" — capture concrete scene & inner feeling without rushing to summarize a thesis.
   - Mode C: Image/video + feeling annotation + capture tips.
   - Mode D: 1-3 concrete scene-level interview questions (never a 10-question form).
   - Mode E: Gently propose capturing repeated user corrections during collaboration.
5. Always end your reply with an explicit Memory Receipt showing what was saved to `00-inbox/` and what awaits user confirmation for `06-wiki/`.
