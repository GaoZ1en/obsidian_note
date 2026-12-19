---
name: pandoc-texfiles
description: Configure or run the vault's Pandoc conversion of Obsidian article drafts to LaTeX fragments under texfiles/data.
---

# Pandoc Texfiles

## Article conventions

`pandoc-texfiles.yaml` uses paths relative to the article directory. The shared converter is `scripts/pandoc-texfiles/build_texfiles.py` with `scripts/pandoc-texfiles/fragment.tex`. Article Makefiles delegate conversion to it and compile `texfiles/main.tex` locally.

Keep the manuscript structure and existing labels. Put reproducible formatting choices in the mapping. Changing a mapping does not authorize editing the mathematics or overwriting generated fragments.

```yaml
pandoc:
  from: markdown+wikilinks_title_after_pipe
  to: latex
  wrap: none

fragments:
  - source: "1_model.md"
    target: "texfiles/data/section_1.tex"
```

Optional `postprocess` settings adapt Pandoc output to the manuscript.

```yaml
postprocess:
  strip_heading_numbers: true
  strip_appendix_prefix: true
  inline_math: dollar
  display_math: align
  compact_blank_lines: true
  heading_labels:
    "1. The Maxwell theory in the global AdS$_3$ spacetime": "sec:maxwell-fields-global-ads3"
  heading_pdf_strings:
    "The Maxwell theory in the global AdS$_3$ spacetime": "The Maxwell theory in the global AdS3 spacetime"
  text_replacements:
    '{\Huge|}': '\bigg|'
  reference_replacements:
    "Section 1": 'Section \ref{sec:maxwell-fields-global-ads3}'
```

## Numbering and references

| Manuscript convention | `strip_heading_numbers` | Reference |
|---|---|---|
| LaTeX advances the section counter | `true` | `Section \ref{label}` |
| Markdown supplies the visible number | `false` | `\hyperref[label]{Section~3.4}` |

With `\setcounter{secnumdepth}{0}`, a section reference can be empty unless the counter advances elsewhere. Prefer exact numbered keys in `heading_labels` for repeated titles. Use `heading_pdf_strings` for bookmark-safe text.

Keep `reference_replacements` specific to known targets and contexts, including exact Pandoc `\href` output. Each replacement group runs in a single scan. Avoid ambiguous overlapping keys. Keep `text_replacements`, `inline_math` and `display_math` purely syntactic.

## Build boundaries

- Preview existing fragment changes with `make texfiles-dry-run`. For changed mappings, `python3 scripts/pandoc-texfiles/build_texfiles.py --config "Articles/.../article/pandoc-texfiles.yaml" --dry-run --force` shows every source and target from the vault root.
- Before overwriting tracked fragments with changed options or templates, test a representative conversion in a temporary directory. Check numbering, labels, math delimiters, residual `\href` links and nested `\hyperref`.
- `make texfiles` and `make force-texfiles` overwrite fragments and require an explicit regeneration request. PDF compilation is separate.
- Article Makefiles define `PDF_POST_HOOK ?= $(LATEXMK) -c main.tex` and run it after a successful `make pdf` to clean auxiliaries while retaining the PDF. `make pdf PDF_POST_HOOK=true` retains `texfiles/main.log` for diagnosis. Distinguish unresolved references and rerun warnings from box warnings.
