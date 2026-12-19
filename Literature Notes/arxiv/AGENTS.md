# AGENTS.md — arXiv Literature Notes

`Literature Notes/arxiv/profile.md` defines koishi's research priorities and the expected depth of each recommendation.

## Daily Digest

The day's Markdown files belong in `Literature Notes/arxiv/YYYY/MM/DD/` by Beijing date. The official arXiv issue date may differ.

- `YYYY_MM_DD_inventory.md`: the latest official arXiv listings within the profile's scope, with a deduplicated total.
- `YYYY_MM_DD_overview.md`: Beijing date, official issue date and title, inventory link and total, recommended reading order, and why each paper matters for current research. Short introductions belong here. The overview is still present when there are no recommendations or no new issue, or when arXiv is unavailable. State any gaps in coverage or source access that affect the recommendations.
- `Paper Title (arXivIDvN).md`: a separate note for each high-priority paper, with the paper's own notation and technical structure. Mark incomplete notes and the reason in both the note and the overview.

Include unread candidates, author observations, tracked version updates, and missed-paper corrections when relevant. For updates, give the local note path, old and latest versions, source URL, and any apparent change in relevance from the abstract or comments.

## Detailed Note Frontmatter

```yaml
---
paper id: 2604.09928v1
title: Paper Title Here
authors:
  - Author One
  - Author Two
publication date: 2026-04-10T22:03
abstract: |-
  Source abstract text or a faithful source-derived abstract summary.
comments: "26 pages"
url: https://arxiv.org/abs/2604.09928v1
summary: "One-sentence note-specific summary of why this paper matters here."
tags: []
---
```

A `pdf` field is appropriate only for an existing matching attachment.

## Scope of Changes

- Daily changes are limited to that day's Markdown files. No changes to older notes, no new attachments or retrieval artifacts in the vault, and no Git commits.
- New wiki-links are limited to the day's overview and its detailed notes. No unrelated links or tags.
- Weekly digests are separate from daily notes and leave the daily files and research profile unchanged.
