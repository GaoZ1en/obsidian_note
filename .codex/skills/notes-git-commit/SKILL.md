---
name: notes-git-commit
description: Review vault changes for a commit, draft an English commit message, or stage and commit authorized paths.
---

# Notes Git Commit

## Scope

Base the description on the actual changes, including untracked files and the contents of each Markdown file in scope. A request for a draft or review does not authorize staging or committing.

Commit only with an approved English message. Show the proposed wording if approval is still needed. Stage only confirmed paths with `git add -- <paths>`. In a mixed worktree, avoid `git add -A` and preserve unrelated changes, including existing staged work. Check the staged paths and `git diff --cached --check` against the approved scope. Distinguish any remaining changes from the commit.

Exclude `.obsidian/`, `Attachments/`, `.keep-the-rhythm/`, generated caches, PDFs, editor state and unrelated notes, scripts or tools unless explicitly included by path.

## Commit Message Format

```text
<type>: <short summary>

Changed files:
- `path/to/file.md` - brief description of content
- `path/to/file2.md` - brief description of content

Details:
- Optional higher-level summary of what was added or modified
```

## Commit Types

- `notes`
- `update`
- `literature`
- `thesis`
- `refactor`
- `cleanup`
