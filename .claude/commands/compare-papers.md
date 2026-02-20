---
name: compare-papers
description: Compare two or more papers side by side on methods, results, strengths, and weaknesses.
argument-hint: "<filename1.pdf> <filename2.pdf>"
---

Compare two or more papers side by side.

Input: $ARGUMENTS
Format: "<filename1> <filename2> [filename3...]" -- e.g. "Juliet_RV_2019.pdf statistical_RV.pdf standard_RV.pdf"

Follow this process:

## Step 1 - Parse Input

Split the arguments into individual PDF filenames.

## Step 2 - Load Context

For each paper:
- If a summary exists in `papers/summaries/`, read it.
- If no summary exists, read pages 1-5 of the PDF (abstract, intro, methods overview).

## Step 3 - Comparison

Write a comparison to `papers/summaries/comparison_<paper1>_vs_<paper2>.md` with:

```markdown
# Paper Comparison

**Papers**: <list>
**Generated**: <date>

## At a Glance

| Aspect | Paper 1 | Paper 2 | ... |
|--------|---------|---------|-----|
| Year | | | |
| Core method | | | |
| Data source | | | |
| Key finding | | | |
| Sample size | | | |

## Shared Goals / Questions

(What problem do these papers both try to solve?)

## Methodological Differences

(How do their approaches differ? Which is more rigorous/generalizable?)

## Results Comparison

(Do they agree? Where do they diverge? Why might they diverge?)

## Strengths and Weaknesses

### Paper 1
- Strengths: ...
- Weaknesses: ...

### Paper 2
- Strengths: ...
- Weaknesses: ...

## Which to Use When

(Practical guidance: when would you choose one approach over the other?)

## Key Takeaway

(1-2 sentences on what we learn from comparing these papers)
```

Keep it structured and scannable -- this is meant for quick reference.
