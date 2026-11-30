---
name: kb-git-sync
description: >-
  Use this skill when the user invokes /push-check, asks to commit/push changes ("帮我推了吧"),
  or when workspace changes reach ~7 files or a high-value milestone (project progress,
  task completion, deep discussion conclusion, or 06-wiki promotion) outside the snooze cooldown.
---

# Git Traceability & Fine-Grained Sync (`kb-git-sync`)

1. Read `AGENTS.md`, `05-skills/git-sync.md`, and `_context/git-push-state.md` (if present).
2. Never run `git add`, `git commit`, or `git push` automatically during normal inbox/fragment capture.
3. Check `git status --porcelain` only when:
   - User explicitly runs `/push-check` or asks about pending changes / pushing; OR
   - Accumulated uncommitted changes reach ~7 files, or a high-value semantic milestone occurs (major `01-projects/` progress, task/observation completion, `06-wiki/` promotion, or a clear deep discussion conclusion), **and** `_context/git-push-state.md` is not in an active snooze cooldown.
4. When reminding: inspect both Agent edits and manual Obsidian edits, split them into fine-grained topic/conversation groups, and draft each group with a concise title + 2-3 bullet points explaining the reason, new content, and progress. Update `_context/git-push-state.md` as `snoozed` if the user ignores the reminder.
5. Only when the user explicitly approves (e.g. "帮我推了吧"), stage each group explicitly (`git add -- <files>`), commit with UTF-8 safe multiline messages, run `git push`, and reset `_context/git-push-state.md`.
