---
name: kb-media-ingest
description: >-
  Use this skill whenever the user drops images or photos in chat as part of a
  practice session, study log, or event ("Trigger A" unified attachment workflow),
  so images are archived flat in 03-resources/attachments/ and linked via event notes,
  YAML keywords, summary-level full-text retrieval, and Obsidian Bases.
---

# Unified Media Ingest (`kb-media-ingest`)

Follow `AGENTS.md` and `05-skills/media-ingest.md`:

1. **Flat Attachment Archiving (Do Not Modify Original Image Bytes)**:
   - Rename uploaded image(s) semantically (`YYYY-MM-DD-<project-or-topic>-<seq>.<ext>`) and place them directly into `03-resources/attachments/` without creating topic or date subfolders.
2. **One Note per Event / Practice Session (`03-resources/templates/tpl-media-event.md`)**:
   - Create (or append to) a Markdown note in the target project folder (e.g. `01-projects/<project>/`) or `00-inbox/daily/` if no project applies.
   - Populate YAML frontmatter: `type: practice-log`, `project`, `action`, `feeling`, `keywords` (list of searchable keywords visible in or describing the images), `attachments` (wikilinks to the image files), `tags` (`#mod/photo`), and `related` wikilinks.
3. **Summary-Level Full-Text Search Layer**:
   - In the note body, write a structured summary of each image: source/context, verbatim handwritten annotations, core actions/methods, and explicitly requested extractions (e.g. `Agent 生词本` vocabulary) without doing exhaustive verbatim OCR of every printed word unless asked.
   - Embed the images with `![[filename.ext]]` so Obsidian renders them inline and `03-resources/图片与练习总表.base` picks up the note automatically.
4. **Daily Inbox & Queue Sync**:
   - Record/link the event in `00-inbox/daily/YYYY-MM-DD.md` and update `_context/inbox-queue.md` if there are tacit clues or unreviewed drafts.
   - Always finish with an explicit Memory Receipt.
