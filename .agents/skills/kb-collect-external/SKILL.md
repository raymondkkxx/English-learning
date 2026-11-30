---
name: kb-collect-external
description: >-
  Use this skill whenever the user shares a URL, article, PDF, document, code repository,
  or external excerpt (with or without /capture) to collect high-signal knowledge into the
  personal knowledge base without distorting original intent.
---

# Collect External Knowledge (`kb-collect-external`)

1. Read `AGENTS.md` and `05-skills/collect-external.md` before processing.
2. Load `_context/wiki-index.md` to check duplicates, related concepts, and conflicts.
3. Use template `03-resources/templates/tpl-source-external.md`, preserving verbatim quotes (`>`) and source metadata.
4. Write the draft to `00-inbox/_staging/YYYY-MM-DD-slug.md` (`status: inbox`, `reviewed_by_user: false`), register it in `_context/inbox-queue.md`, and wait for user confirmation before promoting to `06-wiki/sources/`.
5. Always end your reply with an explicit Memory Receipt stating what was written to short-term Inbox vs. proposed for long-term Wiki.
