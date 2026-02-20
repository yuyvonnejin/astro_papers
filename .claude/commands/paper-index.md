---
name: paper-index
description: Show the status of all papers in the collection - which are summarized, which are pending.
---

Show the status of all papers in the collection.

No arguments needed. Ignore $ARGUMENTS.

## Process

1. List all PDF files in `papers/`.
2. List all summary files in `papers/summaries/`.
3. Match PDFs to summaries by filename.
4. For each PDF WITHOUT a summary, read pages 1-2 to extract: title, authors, year (from the abstract/header).
5. For each PDF WITH a summary, read the summary header for metadata.

## Output

Print a formatted table to the console (do NOT write to a file):

```
## Paper Collection Index

### Summarized (ready for Q&A)
| # | File | Title | Year | Pages |
|---|------|-------|------|-------|
| 1 | ... | ... | ... | ... |

### Not Yet Summarized
| # | File | Title (from abstract) | Year |
|---|------|----------------------|------|
| 1 | ... | ... | ... |

### Literature Reviews
| # | File | Topic | Date |
|---|------|-------|------|
| 1 | ... | ... | ... |

Total: X papers (Y summarized, Z pending)
Tip: Run /project:read-paper <filename> to process a paper.
```

Group papers by topic area if possible (RV, Transit, Stellar, Cosmology, etc.) based on filename and abstract keywords.
